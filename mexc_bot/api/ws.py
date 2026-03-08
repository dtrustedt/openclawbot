from __future__ import annotations
import asyncio
import json
import logging
import websockets

logger = logging.getLogger(__name__)


class PublicWSClient:
    def __init__(self, url: str):
        self.url = url

    async def stream(self, channel_payloads: list[dict], on_message):
        async with websockets.connect(self.url, ping_interval=15) as ws:
            for p in channel_payloads:
                await ws.send(json.dumps(p))
            while True:
                msg = await ws.recv()
                on_message(json.loads(msg))

    async def heartbeat(self):
        while True:
            logger.debug("ws heartbeat")
            await asyncio.sleep(15)
