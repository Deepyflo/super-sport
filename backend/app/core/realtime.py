from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from fastapi import WebSocket


class ConnectionManager:
    """Gestion des connexions WebSocket actives, indexées par utilisateur."""

    def __init__(self) -> None:
        self._connections: dict[int, set[WebSocket]] = defaultdict(set)

    async def connect(self, user_id: int, websocket: WebSocket) -> bool:
        await websocket.accept()
        was_online = bool(self._connections[user_id])
        self._connections[user_id].add(websocket)
        return not was_online

    async def disconnect(self, user_id: int, websocket: WebSocket) -> bool:
        connections = self._connections.get(user_id)
        if not connections:
            return False
        connections.discard(websocket)
        if not connections:
            self._connections.pop(user_id, None)
            return True
        return False

    def is_online(self, user_id: int) -> bool:
        return bool(self._connections.get(user_id))

    async def send_to_user(self, user_id: int, payload: dict) -> None:
        for websocket in list(self._connections.get(user_id, ())):
            try:
                await websocket.send_json(payload)
            except Exception:  # noqa: BLE001 - connexion fermée ou invalide
                went_offline = await self.disconnect(user_id, websocket)
                if went_offline:
                    await self.broadcast_presence(user_id, False)

    async def broadcast(self, user_ids: Iterable[int], payload: dict) -> None:
        for user_id in set(user_ids):
            await self.send_to_user(user_id, payload)

    async def broadcast_presence(self, user_id: int, is_online: bool) -> None:
        await self.broadcast(
            set(self._connections) - {user_id},
            {"type": "presence.changed", "user_id": user_id, "is_online": is_online},
        )


connection_manager = ConnectionManager()
