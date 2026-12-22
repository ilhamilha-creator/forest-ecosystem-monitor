"""
WebSocket Endpoints
Real-time updates for sensor data and alerts
"""

import logging
from typing import Optional

from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query
from sqlalchemy import select

from app.core.database import AsyncSessionLocal
from app.core.security import decode_token
from app.core.ws import manager
from app.models.user import User

logger = logging.getLogger(__name__)

router = APIRouter()


async def _authenticate(token: Optional[str]) -> Optional[User]:
    """Validate JWT access token and return the user"""
    if not token:
        return None
    payload = decode_token(token)
    if payload is None or payload.get("type") != "access":
        return None
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(User).where(User.id == payload.get("sub")))
        user = result.scalar_one_or_none()
        if user and user.is_active:
            return user
    return None


@router.websocket("/sensor-updates")
async def websocket_sensor_updates(
    websocket: WebSocket,
    token: Optional[str] = Query(default=None),
):
    """WebSocket endpoint for real-time sensor updates (requires JWT)"""
    user = await _authenticate(token)
    if user is None:
        await websocket.close(code=4401)
        return

    await manager.connect(websocket)
    logger.info(f"WebSocket connected: user_id={user.id}")
    try:
        while True:
            # Clients may send pings/acks; only server-originated messages
            # (sensor data relayed from the MQTT pipeline) are broadcast.
            data = await websocket.receive_json()
            if data.get("type") == "ping":
                await websocket.send_json({"type": "pong"})
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        logger.info(f"WebSocket disconnected: user_id={user.id}")
