"""
MQTT Client for IoT Sensor Communication
paho-mqtt 2.x - non-blocking connect, auto-reconnect, async callbacks
"""

import asyncio
import json
import logging
import threading
from typing import Callable, Coroutine, Optional

from paho.mqtt.client import CallbackAPIVersion, Client as MQTTClient

from app.core.config import settings

logger = logging.getLogger(__name__)

MessageCallback = Callable[[str, dict], Coroutine]


class MQTTManager:
    """MQTT connection manager"""

    def __init__(self):
        self.client: Optional[MQTTClient] = None
        self.connected = False
        self.message_callbacks: list[MessageCallback] = []
        self._connected_event = threading.Event()
        self._loop: Optional[asyncio.AbstractEventLoop] = None

    async def connect(self):
        """Connect to MQTT broker (non-blocking)"""
        try:
            self._loop = asyncio.get_running_loop()
            self.client = MQTTClient(
                callback_api_version=CallbackAPIVersion.VERSION2,
                client_id="forest_monitor_server",
                reconnect_on_failure=True,
            )
            self.client.on_connect = self._on_connect
            self.client.on_message = self._on_message
            self.client.on_disconnect = self._on_disconnect

            broker_url = settings.MQTT_BROKER_URL.replace("mqtt://", "").replace("mqtts://", "")
            host, _, port = broker_url.partition(":")
            port = int(port) if port else 1883

            await asyncio.to_thread(
                self.client.username_pw_set,
                settings.MQTT_USERNAME,
                settings.MQTT_PASSWORD,
            )
            # connect() blocks until CONNACK/timeout - run in thread
            await asyncio.to_thread(self.client.connect, host, port, 60)
            self.client.loop_start()

            # Wait briefly for the CONNACK callback
            connected = await asyncio.to_thread(self._connected_event.wait, 5)
            if connected:
                logger.info("MQTT client connected")
            else:
                logger.warning("MQTT connect timed out - will retry in background")

        except Exception as e:
            logger.error(f"MQTT connection failed: {e}")
            # Do not raise: the app must keep running without the broker

    async def disconnect(self):
        """Disconnect from MQTT broker"""
        if self.client:
            self.client.loop_stop()
            self.client.disconnect()
            self.connected = False
            self._connected_event.clear()
            logger.info("MQTT client disconnected")

    def _on_connect(self, client, userdata, flags, reason_code, properties):
        """Callback when MQTT client connects (paho 2.x signature)"""
        if reason_code.is_failure:
            logger.error(f"MQTT connection failed: {reason_code}")
            return
        self.connected = True
        self._connected_event.set()
        logger.info("MQTT client connected successfully")
        topic = f"{settings.MQTT_TOPIC_PREFIX}/#"
        client.subscribe(topic)
        logger.info(f"Subscribed to topic: {topic}")

    def _on_disconnect(self, client, userdata, disconnect_flags, reason_code, properties):
        """Callback when MQTT client disconnects (paho 2.x signature)"""
        self.connected = False
        self._connected_event.clear()
        logger.warning(f"MQTT client disconnected: {reason_code}")

    def _on_message(self, client, userdata, msg):
        """Callback when MQTT message is received - schedules async handlers"""
        try:
            topic = msg.topic
            payload = msg.payload.decode()
            data = json.loads(payload)
        except Exception as e:
            logger.error(f"Invalid MQTT message on {msg.topic}: {e}")
            return

        logger.debug(f"Received message on {topic}: {data}")

        if self._loop is None:
            return
        for callback in self.message_callbacks:
            try:
                asyncio.run_coroutine_threadsafe(callback(topic, data), self._loop)
            except Exception as e:
                logger.error(f"Error scheduling MQTT callback: {e}")

    def add_message_callback(self, callback: MessageCallback):
        """Register an async callback for incoming messages"""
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
