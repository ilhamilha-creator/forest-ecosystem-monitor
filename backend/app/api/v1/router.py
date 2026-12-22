"""
API v1 Router
Aggregates all v1 endpoint routers under /api/v1
"""

from fastapi import APIRouter

from app.api.v1.endpoints import (
    auth,
    users,
    sensors,
    predictions,
    alerts,
    chatbot,
    admin,
    stats,
    websocket,
)

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(sensors.router, prefix="/sensors", tags=["Sensors / IoT"])
api_router.include_router(predictions.router, prefix="/predictions", tags=["Predictions / ML"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])
api_router.include_router(chatbot.router, prefix="/chatbot", tags=["Chatbot"])
api_router.include_router(admin.router, prefix="/admin", tags=["Administration"])
api_router.include_router(stats.router, prefix="/stats", tags=["Statistics"])
api_router.include_router(websocket.router, prefix="/ws", tags=["WebSocket"])
