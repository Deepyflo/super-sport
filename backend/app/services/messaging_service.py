from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleError, NotFoundError
from app.core.realtime import connection_manager
from app.core.time import ensure_aware
from app.models.messaging import Message
from app.models.user import User
from app.repositories.messaging_repository import MessageRepository
from app.repositories.user_repository import UserRepository
from app.schemas.messaging import MessageCreate


class MessagingService:
    """Messagerie instantanée entre utilisateurs actifs."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.messages = MessageRepository(db)
        self.users = UserRepository(db)

    def list_contacts(self, user_id: int) -> list[dict]:
        contacts: list[dict] = []
        for user in self.users.list():
            if not user.is_active or user.id == user_id:
                continue
            latest = self.messages.latest_between(user_id, user.id)
            contacts.append(
                {
                    "id": user.id,
                    "username": user.username,
                    "full_name": user.full_name,
                    "role": user.role.value,
                    "avatar_url": user.avatar_url,
                    "level": user.level,
                    "is_online": connection_manager.is_online(user.id),
                    "unread_count": self.messages.count_unread_from(user_id, user.id),
                    "last_message": latest.body if latest else None,
                    "last_message_at": latest.created_at if latest else None,
                    "last_message_from_me": latest.sender_id == user_id if latest else False,
                }
            )

        def sort_key(contact: dict) -> tuple:
            last_message_at = contact["last_message_at"]
            if last_message_at is None:
                return (1, 0.0, contact["full_name"].lower())
            return (0, -ensure_aware(last_message_at).timestamp(), contact["full_name"].lower())

        contacts.sort(key=sort_key)
        return contacts

    def list_messages(self, user_id: int, peer_id: int, limit: int = 100) -> list[dict]:
        peer = self._get_peer(peer_id)
        if peer.id == user_id:
            raise BusinessRuleError("Impossible de consulter une conversation avec vous-même")
        return [self._serialize(message) for message in self.messages.list_conversation(user_id, peer_id, limit)]

    def send_message(self, sender_id: int, payload: MessageCreate) -> dict:
        if sender_id == payload.recipient_id:
            raise BusinessRuleError("Vous ne pouvez pas vous envoyer un message")
        recipient = self._get_peer(payload.recipient_id)
        sender = self.users.get(sender_id)
        if not sender:
            raise NotFoundError("Expéditeur introuvable")
        body = payload.body.strip()
        if not body:
            raise BusinessRuleError("Le message ne peut pas être vide")

        message = Message(sender_id=sender_id, recipient_id=recipient.id, body=body)
        self.messages.add(message)
        self.db.commit()
        self.messages.refresh(message)
        return self._serialize(message, sender=sender, recipient=recipient)

    def mark_conversation_read(self, user_id: int, peer_id: int) -> dict:
        peer = self._get_peer(peer_id)
        if peer.id == user_id:
            raise BusinessRuleError("Impossible de marquer une conversation avec vous-même")
        read_at = datetime.now(UTC)
        updated = self.messages.mark_read(user_id, peer_id, read_at)
        self.db.commit()
        return {
            "updated": updated,
            "read_at": read_at,
            "reader_id": user_id,
            "peer_id": peer_id,
        }

    def unread_count(self, user_id: int) -> int:
        return self.messages.count_unread(user_id)

    def _get_peer(self, peer_id: int) -> User:
        peer = self.users.get(peer_id)
        if not peer or not peer.is_active:
            raise NotFoundError("Membre introuvable")
        return peer

    @staticmethod
    def _serialize(
        message: Message, sender: User | None = None, recipient: User | None = None
    ) -> dict:
        sender = sender or message.sender
        recipient = recipient or message.recipient
        return {
            "id": message.id,
            "sender_id": message.sender_id,
            "recipient_id": message.recipient_id,
            "body": message.body,
            "created_at": message.created_at,
            "read_at": message.read_at,
            "sender_name": sender.full_name if sender else "",
            "sender_username": sender.username if sender else "",
            "sender_role": sender.role.value if sender else None,
            "recipient_name": recipient.full_name if recipient else "",
        }
