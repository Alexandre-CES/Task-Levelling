from datetime import datetime, timezone
from enum import Enum as PyEnum

from sqlalchemy import Boolean, Column, DateTime, Enum, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class ActivityEventType(str, PyEnum):
    """Event categories recorded in the player's progression/economy ledger."""

    QUEST_DONE = "QUEST_DONE"
    LEVEL_UP = "LEVEL_UP"
    DECAY = "DECAY"
    REWARD_BOUGHT = "REWARD_BOUGHT"


class Reward(Base):
    """Custom real-life reward item that a player can buy with earned coins."""

    __tablename__ = "rewards"

    id = Column(Integer, primary_key=True, unique=True)
    player_id = Column(
        Integer,
        ForeignKey("players.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    title = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)
    cost_coins = Column(Integer, nullable=False)
    # False for one-time rewards (e.g., buying a specific item)
    is_repeatable = Column(Boolean, default=True, nullable=False)

    player = relationship("Player", back_populates="rewards")


class ActivityLog(Base):
    """Immutable audit log of XP and coin changes for a player."""

    __tablename__ = "activity_logs"

    id = Column(Integer, primary_key=True, unique=True)
    player_id = Column(
        Integer,
        ForeignKey("players.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    event_type = Column(Enum(ActivityEventType), nullable=False)
    description = Column(String(255), nullable=True)
    # Signed deltas: positive when earned, negative when spent
    xp_delta = Column(Integer, default=0, nullable=False)
    coins_delta = Column(Integer, default=0, nullable=False)
    created_at = Column(
        DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )

    player = relationship("Player", back_populates="activity_logs")
