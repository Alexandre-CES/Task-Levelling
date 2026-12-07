from enum import Enum as PyEnum

from sqlalchemy import Column, DateTime, Enum, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class QuestType(str, PyEnum):
    """Quest categories that determine reward multipliers and reset behavior."""

    DAILY = "DAILY"
    EMERGENCY = "EMERGENCY"
    SIDE = "SIDE"
    MAIN_BOSS = "MAIN_BOSS"


class QuestDifficulty(str, PyEnum):
    """Difficulty tiers used to calculate base XP and coin rewards."""

    EASY = "EASY"
    MEDIUM = "MEDIUM"
    HARD = "HARD"
    EPIC = "EPIC"


class QuestStatus(str, PyEnum):
    """Lifecycle states of a quest."""

    PENDING = "PENDING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class Quest(Base):
    """Player task or goal that grants XP, coins, and attribute points on completion."""

    __tablename__ = "quests"

    id = Column(Integer, primary_key=True, unique=True)
    player_id = Column(
        Integer,
        ForeignKey("players.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    title = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)
    type = Column(Enum(QuestType), nullable=False)
    difficulty = Column(Enum(QuestDifficulty), nullable=False)
    status = Column(Enum(QuestStatus), default=QuestStatus.PENDING, nullable=False)
    # Optional self-reference to link daily/side quests under a MAIN_BOSS arc
    parent_quest_id = Column(Integer, ForeignKey("quests.id"), nullable=True)
    # Points to the global Attribute catalog trained when this quest is completed
    attribute_id = Column(Integer, ForeignKey("attributes.id"), nullable=False)
    attribute_gain = Column(Float, default=1.0, nullable=False)
    due_date = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)

    player = relationship("Player", back_populates="quests")
    attribute = relationship("Attribute")
