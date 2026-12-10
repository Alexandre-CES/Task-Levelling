from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.depts import get_current_player, get_session
from app.models.player import Player
from app.schemas.player_schemas import (
    GetPlayerResponseBody,
    PatchAttributesSchema,
    PlayerAttributesResponse,
    RegisterPlayerSchema,
)
from app.services import player_service

router = APIRouter(prefix="/player", tags=["Player"])


@router.get("/status", response_model=GetPlayerResponseBody)
def get_player_status(current_player: Player = Depends(get_current_player)):
    return current_player


@router.get("/attributes", response_model=PlayerAttributesResponse)
def get_player_attributes(
    current_player: Player = Depends(get_current_player),
    session: Session = Depends(get_session),
):
    return player_service.get_player_attributes(session, current_player)


@router.patch("/attributes", response_model=PlayerAttributesResponse)
def spend_attributes(
    payload: PatchAttributesSchema,
    current_player: Player = Depends(get_current_player),
    session: Session = Depends(get_session),
):
    try:
        return player_service.distribute_attributes(
            session, current_player.id, payload
        )
    except ValueError as err:
        raise HTTPException(status_code=400, detail=str(err))


@router.post("/register", status_code=201)
def register_player(
    register_player_schema: RegisterPlayerSchema,
    session: Session = Depends(get_session),
):
    try:
        player = player_service.register_player(session, register_player_schema.name)
    except ValueError as err:
        raise HTTPException(status_code=409, detail=str(err))

    return {"message": "Player registered successfully", "id": player.id}