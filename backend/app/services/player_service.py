from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Attribute, Player, PlayerAttribute
from app.schemas.player_schemas import PatchAttributesSchema


def get_player(session: Session, player_id: int) -> Player:
    player = session.scalar(select(Player).where(Player.id == player_id))
    if not player:
        raise ValueError("Player does not exist")
    return player


def get_player_attributes(session: Session, player: Player) -> dict:
    attributes = session.scalars(
        select(PlayerAttribute).where(PlayerAttribute.player_id == player.id)
    ).all()

    return {
        "attribute_points": player.attribute_points,
        "attributes": attributes,
    }


def register_player(session: Session, name: str) -> Player:
    existing_player = session.scalar(select(Player).where(Player.name == name))
    if existing_player:
        raise ValueError("Player already exists")

    new_player = Player(name=name)

    attributes = session.scalars(select(Attribute)).all()
    new_player.player_attributes = [
        PlayerAttribute(attribute_id=attr.id) for attr in attributes
    ]

    session.add(new_player)
    session.commit()
    session.refresh(new_player)

    return new_player


def distribute_attributes(
    session: Session, player_id: int, payload: PatchAttributesSchema
) -> dict:
    player = session.scalar(select(Player).where(Player.id == player_id))
    if not player:
        raise ValueError("Player not found")

    total_to_spend = sum(item.points_to_add for item in payload.allocations)
    if total_to_spend > player.attribute_points:
        raise ValueError("Not enough attribute points")

    player_attr_map = {pa.attribute_id: pa for pa in player.player_attributes}

    for item in payload.allocations:
        player_attr = player_attr_map.get(item.attribute_id)
        if not player_attr:
            raise ValueError(f"Attribute {item.attribute_id} not found for player")

        player_attr.current_value += float(item.points_to_add)

    player.attribute_points -= total_to_spend

    session.commit()

    return {
        "attribute_points": player.attribute_points,
        "attributes": player.player_attributes,
    }