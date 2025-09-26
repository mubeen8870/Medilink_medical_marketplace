import json
import os
import asyncio
from datetime import datetime

class JsonStore:
    def __init__(self, file_path: str = "data.json"):
        self.file_path = file_path
        parent = os.path.dirname(file_path)
        if parent and not os.path.exists(parent):
            os.makedirs(parent, exist_ok=True)
        if not os.path.exists(file_path):
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("{}")


    async def upsert(self, key: str, id: str, value: dict):
        data = await self._read()
        if not isinstance(data, dict):
            data = {}
        if key not in data:
            data[key] = {}
        data[key][id] = value
        await self._write(data)

    async def delete(self, key: str, id: str):
        data = await self._read()
        if key in data and id in data[key]:
            del data[key][id]
        await self._write(data)

    async def _read(self) -> dict:
        if not os.path.exists(self.file_path):
            return {}
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self._read_sync)

    def _read_sync(self) -> dict:
        with open(self.file_path, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}

    async def _write(self, data: dict):
        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, self._write_sync, data)

    def _write_sync(self, data: dict):
        def default(o):
            if isinstance(o, datetime):
                return o.isoformat()
            return str(o)
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4, default=default)
