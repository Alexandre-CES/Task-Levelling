from fastapi import Depends, Header, HTTPException
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models import Player
from app.services import player_service


# Open and close session
def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


def get_current_player(
    session: Session = Depends(get_session),
    x_player_id: int = Header(default=1),
) -> Player:
    player = player_service.get_player(session, x_player_id)
    if not player:
        raise HTTPException(status_code=404, detail="Player not found")
    return player
