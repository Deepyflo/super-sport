from datetime import datetime

from pydantic import BaseModel, Field, field_validator

from app.models.user import UserRole


class ContactRead(BaseModel):
    id: int
    username: str
    full_name: str
    role: UserRole
    avatar_url: str | None = None
    level: int
    is_online: bool = False
    unread_count: int = 0
    last_message: str | None = None
    last_message_at: datetime | None = None
    last_message_from_me: bool = False


class MessageCreate(BaseModel):
    recipient_id: int = Field(gt=0)
    body: str = Field(min_length=1, max_length=2000)

    @field_validator("body")
    @classmethod
    def strip_body(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Le message ne peut pas être vide")
        return cleaned


class MessageRead(BaseModel):
    id: int
    sender_id: int
    recipient_id: int
    body: str
    created_at: datetime
    read_at: datetime | None = None
    sender_name: str
    sender_username: str
    sender_role: UserRole | None = None
    recipient_name: str


class ReadReceipt(BaseModel):
    updated: int
    read_at: datetime
    reader_id: int
    peer_id: int


class UnreadCount(BaseModel):
    unread_count: int
