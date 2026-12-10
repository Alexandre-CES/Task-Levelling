from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class Player(Base):
    """Represents a user's RPG character profile, progression, and currency."""

    __tablename__ = "players"

    id = Column(Integer, primary_key=True, autoincrement=True, unique=True)
    name = Column(String(20), nullable=False)
    level = Column(Integer, default=1, nullable=False)
    attribute_points = Column(Integer, default=10, nullable=False)
    current_xp = Column(Integer, default=0, nullable=False)
    # Threshold required to reach the next level (computed by XP curve)
    xp_to_next_level = Column(Integer, default=10, nullable=False)
    coins = Column(Integer, default=0, nullable=False)
    daily_streak = Column(Integer, default=0, nullable=False)
    # Tracks the last day the lazy daily reset / decay check ran
    last_reset_date = Column(DateTime, default=datetime.now(timezone.utc), nullable=False)

    # Child entities deleted automatically when the player is removed
    player_attributes = relationship(
        "PlayerAttribute", back_populates="player", cascade="all, delete-orphan"
    )
    quests = relationship(
        "Quest", back_populates="player", cascade="all, delete-orphan"
    )
    rewards = relationship(
        "Reward", back_populates="player", cascade="all, delete-orphan"
    )
    activity_logs = relationship(
        "ActivityLog", back_populates="player", cascade="all, delete-orphan"
    )

    def __init__(self, name: str):
        self.name = name