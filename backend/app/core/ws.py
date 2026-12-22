"""
WebSocket Connection Manager
Shared instance used by endpoints and the IoT ingestion pipeline
"""

import logging
from typing import List

from fastapi import WebSocket

logger = logging.getLogger(__name__)


class ConnectionManager:
    """WebSocket connection manager"""

    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        """Accept a new WebSocket connection"""
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        """Remove a WebSocket connection"""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        """Broadcast a message to all connected clients"""
        for connection in list(self.active_connections):
            try:
                await connection.send_json(message)
            except Exception:
                self.disconnect(connection)

    async def broadcast_sensor_reading(self, payload: dict):
        await self.broadcast({"type": "sensor_reading", "data": payload})

    async def broadcast_alert(self, payload: dict):
        await self.broadcast({"type": "alert", "data": payload})


# Global manager instance
manager = ConnectionManager()
