from enum import Enum as PyEnum

from sqlalchemy import (
    Column,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
)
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
    """Player task or goal that grants XP, coins, and attribute points."""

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
    parent_quest_id = Column(Integer, ForeignKey("quests.id"), nullable=True)
    due_date = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)

    player = relationship("Player", back_populates="quests")
    quest_attributes = relationship(
        "QuestAttribute", back_populates="quest", cascade="all, delete-orphan"
    )


class QuestAttribute(Base):
    """Links a quest to one or more attributes and defines the gain per attribute."""

    __tablename__ = "quest_attributes"
    __table_args__ = (
        UniqueConstraint("quest_id", "attribute_id", name="uq_quest_attribute"),
    )

    id = Column(Integer, primary_key=True, unique=True)
    quest_id = Column(
        Integer,
        ForeignKey("quests.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    attribute_id = Column(
        Integer,
        ForeignKey("attributes.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    gain = Column(Float, default=1.0, nullable=False)

    quest = relationship("Quest", back_populates="quest_attributes")
    attribute = relationship("Attribute")