from __future__ import annotations

from datetime import datetime

from sqlalchemy import func, or_, select, update
from sqlalchemy.orm import Session

from app.models.messaging import Message
from app.repositories.base import BaseRepository


class MessageRepository(BaseRepository[Message]):
    model = Message

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def list_conversation(self, user_id: int, peer_id: int, limit: int = 100) -> list[Message]:
        stmt = (
            select(Message)
            .where(
                or_(
                    (Message.sender_id == user_id) & (Message.recipient_id == peer_id),
                    (Message.sender_id == peer_id) & (Message.recipient_id == user_id),
                )
            )
            .order_by(Message.created_at.desc(), Message.id.desc())
            .limit(limit)
        )
        messages = list(self.db.scalars(stmt).unique().all())
        messages.reverse()
        return messages

    def latest_between(self, user_id: int, peer_id: int) -> Message | None:
        stmt = (
            select(Message)
            .where(
                or_(
                    (Message.sender_id == user_id) & (Message.recipient_id == peer_id),
                    (Message.sender_id == peer_id) & (Message.recipient_id == user_id),
                )
            )
            .order_by(Message.created_at.desc(), Message.id.desc())
            .limit(1)
        )
        return self.db.scalar(stmt)

    def count_unread_from(self, recipient_id: int, sender_id: int) -> int:
        stmt = select(func.count(Message.id)).where(
            Message.recipient_id == recipient_id,
            Message.sender_id == sender_id,
            Message.read_at.is_(None),
        )
        return int(self.db.scalar(stmt) or 0)

    def count_unread(self, recipient_id: int) -> int:
        stmt = select(func.count(Message.id)).where(
            Message.recipient_id == recipient_id,
            Message.read_at.is_(None),
        )
        return int(self.db.scalar(stmt) or 0)

    def mark_read(self, recipient_id: int, sender_id: int, read_at: datetime) -> int:
        stmt = (
            update(Message)
            .where(
                Message.recipient_id == recipient_id,
                Message.sender_id == sender_id,
                Message.read_at.is_(None),
            )
            .values(read_at=read_at)
        )
        result = self.db.execute(stmt)
        return int(result.rowcount or 0)
