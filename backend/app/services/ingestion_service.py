"""
Ingestion Service
MQTT -> Database pipeline: sensor readings, threshold alerts, WS broadcast
"""

import logging
from datetime import datetime
from typing import Any, Dict, List, Optional

from app.core.config import settings
from app.core.database import AsyncSessionLocal
from app.core.ws import manager as ws_manager
from app.models.alert import AlertLevel, AlertStatus
from app.models.sensor import Sensor
from app.repositories import alert_repository as alert_repo
from app.repositories import sensor_repository as sensor_repo

logger = logging.getLogger(__name__)

# Threshold rules per sensor type: (direction, limit, unit, alert_type)
THRESHOLD_RULES: Dict[str, List[tuple]] = {
    "temperature": [("high", settings.TEMPERATURE_CRITICAL, "°C", "wildfire")],
    "humidity": [
        ("low", settings.HUMIDITY_CRITICAL_LOW, "%", "drought"),
        ("high", settings.HUMIDITY_CRITICAL_HIGH, "%", "drought"),
    ],
    "smoke": [("high", settings.SMOKE_CRITICAL, "PPM", "wildfire")],
}

# Map sensor_type -> default unit
DEFAULT_UNITS = {
    "temperature": "°C",
    "humidity": "%",
    "smoke": "PPM",
    "gas": "PPM",
    "motion": "bool",
    "soil_moisture": "%",
    "wind_speed": "km/h",
    "rainfall": "mm",
}


def _extract_device_id(topic: str, data: dict) -> Optional[str]:
    """Device id from payload or topic (forest/sensors/{device_id}[/status])"""
    if data.get("device_id"):
        return data["device_id"]
    parts = topic.split("/")
    if len(parts) >= 3 and parts[-1] != "status":
        return parts[-1]
    return None


def _normalize_readings(data: dict) -> List[Dict[str, Any]]:
    """
    Normalize payload into [{sensor_type, value, unit}] entries.
    Supports:
      {"readings": [{"type": "temperature", "value": 42, "unit": "°C"}, ...]}
      {"temperature": 42, "humidity": 30, ...}
      {"value": 42, "type": "temperature"}
    """
    readings = []

    if isinstance(data.get("readings"), list):
        for r in data["readings"]:
            if isinstance(r, dict) and "value" in r:
                readings.append({
                    "sensor_type": r.get("type") or r.get("sensor_type", "unknown"),
                    "value": float(r["value"]),
                    "unit": r.get("unit"),
                })
        return readings

    for key, value in data.items():
        if key in ("device_id", "timestamp", "status", "battery_level", "location"):
            continue
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            readings.append({
                "sensor_type": key,
                "value": float(value),
                "unit": data.get(f"{key}_unit"),
            })
    return readings


def _check_thresholds(sensor_type: str, value: float) -> Optional[Dict[str, Any]]:
    """Return alert info if value breaches a threshold, else None"""
    rules = THRESHOLD_RULES.get(sensor_type, [])
    for direction, limit, unit, alert_type in rules:
        breached = value > limit if direction == "high" else value < limit
        if not breached:
            continue
        # Severity: ratio beyond the threshold (1.25x => critical)
        ratio = value / limit if direction == "high" else limit / value if value else 99
        level = AlertLevel.CRITICAL if ratio >= 1.25 else AlertLevel.WARNING
        return {
            "alert_type": alert_type,
            "level": level,
            "direction": direction,
            "limit": limit,
            "unit": unit,
        }
    return None


async def _get_or_create_sensor(db, device_id: str, data: dict) -> Sensor:
    """Find sensor by device_id or auto-provision it"""
    sensor = await sensor_repo.get_sensor_by_device_id(db, device_id)
    if sensor:
        return sensor

    sensor_type = "unknown"
    readings = _normalize_readings(data)
    if readings:
        sensor_type = readings[0]["sensor_type"]

    sensor = await sensor_repo.create_sensor(
        db,
        name=f"Auto-{device_id}",
        sensor_type=sensor_type,
        device_id=device_id,
        is_active=True,
    )
    logger.info(f"Auto-provisioned sensor {device_id} (type={sensor_type})")
    return sensor


async def _has_open_alert(db, sensor_id: int, alert_type: str) -> bool:
    """Dedup: skip if an OPEN alert of same type exists for this sensor"""
    from sqlalchemy import select, func
    from app.models.alert import Alert

    result = await db.execute(
        select(func.count(Alert.id)).where(
            Alert.sensor_id == sensor_id,
            Alert.alert_type == alert_type,
            Alert.status == AlertStatus.OPEN,
        )
    )
    return (result.scalar() or 0) > 0


async def handle_sensor_message(topic: str, data: dict):
    """
    Entry point called by MQTT manager for each incoming message.
    Persists readings, evaluates thresholds, creates alerts, broadcasts WS.
    """
    try:
        if topic.endswith("/status") or data.get("status") == "offline":
            await _handle_status_message(topic, data)
            return

        device_id = _extract_device_id(topic, data)
        if not device_id:
            logger.warning(f"MQTT message without device_id on {topic}")
            return

        readings = _normalize_readings(data)
        if not readings:
            logger.debug(f"No readable values in MQTT payload on {topic}")
            return

        async with AsyncSessionLocal() as db:
            sensor = await _get_or_create_sensor(db, device_id, data)
            now = datetime.utcnow()
            created_alerts = []

            for r in readings:
                unit = r["unit"] or DEFAULT_UNITS.get(r["sensor_type"], "")
                reading = await sensor_repo.create_reading(
                    db,
                    sensor_id=sensor.id,
                    value=r["value"],
                    unit=unit,
                    timestamp=now,
                )

                # Threshold check -> alert (deduplicated)
                breach = _check_thresholds(r["sensor_type"], r["value"])
                if breach and not await _has_open_alert(db, sensor.id, breach["alert_type"]):
                    alert = await alert_repo.create_alert(
                        db,
                        title=f"{r['sensor_type'].title()} {breach['direction']} seuil - {sensor.name}",
                        description=(
                            f"Valeur {r['value']}{unit} dépasse le seuil "
                            f"{breach['direction']} de {breach['limit']}{breach['unit']} "
                            f"(capteur {device_id})"
                        ),
                        alert_type=breach["alert_type"],
                        level=breach["level"],
                        status=AlertStatus.OPEN,
                        sensor_id=sensor.id,
                        location_name=sensor.location_name,
                        location_lat=sensor.latitude,
                        location_lon=sensor.longitude,
                    )
                    created_alerts.append(alert)
                    logger.warning(
                        f"ALERT created: {alert.alert_type}/{alert.level.value} "
                        f"sensor={device_id} value={r['value']}{unit}"
                    )

            sensor.last_seen = now
            await db.commit()

        # Broadcast to WebSocket clients (after commit)
        for r in readings:
            await ws_manager.broadcast_sensor_reading({
                "device_id": device_id,
                "sensor_id": sensor.id,
                "sensor_type": r["sensor_type"],
                "value": r["value"],
                "unit": r["unit"] or DEFAULT_UNITS.get(r["sensor_type"], ""),
                "timestamp": now.isoformat(),
            })

        for alert in created_alerts:
            await ws_manager.broadcast_alert({
                "id": alert.id,
                "alert_type": alert.alert_type,
                "level": alert.level.value if hasattr(alert.level, "value") else alert.level,
                "title": alert.title,
                "sensor_id": alert.sensor_id,
                "triggered_at": alert.triggered_at.isoformat() if alert.triggered_at else None,
            })

    except Exception as e:
        logger.error(f"Ingestion error on {topic}: {e}", exc_info=True)


async def _handle_status_message(topic: str, data: dict):
    """Handle device status/heartbeat messages"""
    device_id = _extract_device_id(topic, data) or data.get("device_id")
    if not device_id:
        return
    try:
        async with AsyncSessionLocal() as db:
            sensor = await sensor_repo.get_sensor_by_device_id(db, device_id)
            if sensor:
                status_val = data.get("status", "online")
                sensor.is_active = status_val != "offline"
                sensor.last_seen = datetime.utcnow()
                if "battery_level" in data:
                    sensor.battery_level = float(data["battery_level"])
                await db.commit()
                logger.info(f"Sensor {device_id} status={status_val}")
    except Exception as e:
        logger.error(f"Status handling error for {device_id}: {e}")
