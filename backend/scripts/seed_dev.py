"""
Dev seed script - creates demo data (admin user, sensors, readings, alerts)
Usage: cd backend && python scripts/seed_dev.py
"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy import select

from app.core.database import AsyncSessionLocal, engine, Base
from app.core.security import get_password_hash
from app.models.user import User, UserRole
from app.models.sensor import Sensor, SensorReading
from app.models.alert import Alert, AlertLevel, AlertStatus


async def seed():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as db:
        # Admin user (change password in real deployments)
        existing = await db.execute(select(User).where(User.username == "admin"))
        if not existing.scalar_one_or_none():
            db.add(User(
                email="admin@forest-monitor.com",
                username="admin",
                hashed_password=get_password_hash("AdminPass123!"),
                full_name="Administrator",
                role=UserRole.ADMIN,
                is_active=True,
                is_verified=True,
            ))
            print("Created admin user (admin / AdminPass123!)")

        # Demo sensors
        demo_sensors = [
            dict(name="Capteur Temp Nord", sensor_type="temperature", device_id="SNS-TEMP-001",
                 location_name="Forêt Nord", latitude=48.8566, longitude=2.3522),
            dict(name="Capteur Humidité Est", sensor_type="humidity", device_id="SNS-HUM-002",
                 location_name="Forêt Est", latitude=48.8606, longitude=2.3376),
            dict(name="Capteur Fumée Sud", sensor_type="smoke", device_id="SNS-SMK-003",
                 location_name="Forêt Sud", latitude=48.8534, longitude=2.3488),
        ]
        sensors = []
        for s in demo_sensors:
            res = await db.execute(select(Sensor).where(Sensor.device_id == s["device_id"]))
            sensor = res.scalar_one_or_none()
            if not sensor:
                sensor = Sensor(**s, is_active=True)
                db.add(sensor)
                await db.flush()
                print(f"Created sensor {s['device_id']}")
            sensors.append(sensor)

        # Demo readings (last 24h, hourly)
        from datetime import datetime, timedelta
        import random
        random.seed(42)
        for sensor in sensors:
            base = {"temperature": 22.0, "humidity": 60.0, "smoke": 50.0}[sensor.sensor_type]
            for h in range(24):
                ts = datetime.utcnow() - timedelta(hours=23 - h)
                jitter = random.uniform(-3, 3)
                db.add(SensorReading(
                    sensor_id=sensor.id,
                    value=round(base + jitter, 2),
                    unit={"temperature": "°C", "humidity": "%", "smoke": "PPM"}[sensor.sensor_type],
                    timestamp=ts,
                ))
        print("Created demo readings (72)")

        # Demo alert
        res = await db.execute(select(Alert).where(Alert.title == "Alerte démo - Température élevée"))
        if not res.scalar_one_or_none():
            db.add(Alert(
                title="Alerte démo - Température élevée",
                description="Température anormalement élevée détectée par le capteur Nord",
                alert_type="wildfire",
                level=AlertLevel.WARNING,
                status=AlertStatus.OPEN,
                location_name="Forêt Nord",
                sensor_id=sensors[0].id,
                location_lat=48.8566,
                location_lon=2.3522,
            ))
            print("Created demo alert")

        await db.commit()

    await engine.dispose()
    print("Seed complete.")


if __name__ == "__main__":
    asyncio.run(seed())
