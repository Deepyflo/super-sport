from fastapi import APIRouter, Depends, Query, WebSocket, WebSocketDisconnect, status
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session

from app.core.deps import get_active_user_from_token, get_current_user
from app.core.realtime import connection_manager
from app.database.session import get_db
from app.models.user import User
from app.schemas.messaging import (
    ContactRead,
    MessageCreate,
    MessageRead,
    ReadReceipt,
    UnreadCount,
)
from app.services.messaging_service import MessagingService

router = APIRouter(prefix="/messaging", tags=["Messagerie"])


@router.get("/contacts", response_model=list[ContactRead])
def list_contacts(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> list[dict]:
    return MessagingService(db).list_contacts(user.id)


@router.get("/unread", response_model=UnreadCount)
def unread_count(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> dict:
    return {"unread_count": MessagingService(db).unread_count(user.id)}


@router.get("/conversations/{peer_id}/messages", response_model=list[MessageRead])
def list_messages(
    peer_id: int,
    limit: int = Query(default=100, ge=1, le=200),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[dict]:
    return MessagingService(db).list_messages(user.id, peer_id, limit)


@router.post("/messages", response_model=MessageRead, status_code=status.HTTP_201_CREATED)
async def send_message(
    payload: MessageCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    message = MessagingService(db).send_message(user.id, payload)
    await connection_manager.broadcast(
        [user.id, payload.recipient_id],
        {"type": "message.created", "message": jsonable_encoder(message)},
    )
    return message


@router.post("/conversations/{peer_id}/read", response_model=ReadReceipt)
async def mark_conversation_read(
    peer_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    receipt = MessagingService(db).mark_conversation_read(user.id, peer_id)
    await connection_manager.broadcast(
        [user.id, peer_id],
        {"type": "messages.read", **jsonable_encoder(receipt)},
    )
    return receipt


@router.websocket("/ws")
async def messaging_websocket(
    websocket: WebSocket,
    token: str | None = Query(default=None),
    db: Session = Depends(get_db),
) -> None:
    user = get_active_user_from_token(token, db)
    if not user:
        await websocket.close(code=4401)
        return

    went_online = await connection_manager.connect(user.id, websocket)
    if went_online:
        await connection_manager.broadcast_presence(user.id, True)
    try:
        await websocket.send_json({"type": "connected", "user_id": user.id})
        while True:
            data = await websocket.receive_text()
            if data == "ping":
                await websocket.send_json({"type": "pong"})
    except WebSocketDisconnect:
        pass
    finally:
        went_offline = await connection_manager.disconnect(user.id, websocket)
        if went_offline:
            await connection_manager.broadcast_presence(user.id, False)
