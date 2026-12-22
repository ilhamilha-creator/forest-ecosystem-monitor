"""
MQTT Client for IoT Sensor Communication
Handles real-time sensor data from MQTT broker
"""

import asyncio
import json
import logging
from typing import Callable, Optional
from paho.mqtt.client import Client as MQTTClient
from app.core.config import settings

logger = logging.getLogger(__name__)


class MQTTManager:
    """MQTT connection manager"""

    def __init__(self):
        self.client: Optional[MQTTClient] = None
        self.connected = False
        self.message_callbacks: list[Callable] = []

    async def connect(self):
        """Connect to MQTT broker"""
        try:
            self.client = MQTTClient(client_id="forest_monitor_server")
            self.client.on_connect = self._on_connect
            self.client.on_message = self._on_message
            self.client.on_disconnect = self._on_disconnect

            # Parse broker URL
            broker_url = settings.MQTT_BROKER_URL.replace("mqtt://", "")
            host, port = broker_url.split(":") if ":" in broker_url else (broker_url, 1883)

            self.client.username_pw_set(settings.MQTT_USERNAME, settings.MQTT_PASSWORD)
            self.client.connect(host, int(port), 60)

            # Start loop in background
            self.client.loop_start()

            # Wait for connection
            await asyncio.sleep(1)
            logger.info("✅ MQTT client connected")

        except Exception as e:
            logger.error(f"❌ MQTT connection failed: {e}")
            raise

    async def disconnect(self):
        """Disconnect from MQTT broker"""
        if self.client:
            self.client.loop_stop()
            self.client.disconnect()
            self.connected = False
            logger.info("MQTT client disconnected")

    def _on_connect(self, client, userdata, flags, rc):
        """Callback when MQTT client connects"""
        if rc == 0:
            self.connected = True
            logger.info("MQTT client connected successfully")
            # Subscribe to sensor topics
            topic = f"{settings.MQTT_TOPIC_PREFIX}/#"
            client.subscribe(topic)
            logger.info(f"Subscribed to topic: {topic}")
        else:
            logger.error(f"MQTT connection failed with code {rc}")

    def _on_disconnect(self, client, userdata, rc):
        """Callback when MQTT client disconnects"""
        self.connected = False
        logger.warning(f"MQTT client disconnected with code {rc}")

    def _on_message(self, client, userdata, msg):
        """Callback when MQTT message is received"""
        try:
            topic = msg.topic
            payload = msg.payload.decode()
            data = json.loads(payload)

            logger.debug(f"Received message on {topic}: {data}")

            # Trigger callbacks
            for callback in self.message_callbacks:
                try:
                    callback(topic, data)
                except Exception as e:
                    logger.error(f"Error in message callback: {e}")

        except Exception as e:
            logger.error(f"Error processing MQTT message: {e}")

    def add_message_callback(self, callback: Callable):
        """Add a callback function for incoming messages"""
        self.message_callbacks.append(callback)

    async def publish(self, topic: str, payload: dict):
        """Publish a message to MQTT broker"""
        if not self.client or not self.connected:
            logger.error("MQTT client not connected")
            return

        try:
            self.client.publish(topic, json.dumps(payload))
            logger.debug(f"Published to {topic}: {payload}")
        except Exception as e:
            logger.error(f"Error publishing MQTT message: {e}")


# Global MQTT manager instance
mqtt_manager = MQTTManager()
