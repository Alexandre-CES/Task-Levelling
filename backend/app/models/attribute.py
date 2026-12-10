from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship

from app.core.database import Base


class Attribute(Base):
    """Global catalog of fixed RPG attributes (e.g., Strength, Intelligence)."""

    __tablename__ = "attributes"

    id = Column(Integer, primary_key=True, unique=True)
    name = Column(String(20), unique=True, nullable=False)
    short_name = Column(String(3), unique=True, nullable=False) #STR, INT, DEX
    icon = Column(String(50), nullable=False)
    # Default points lost per missed daily quest linked to this attribute
    decay_rate_per_miss = Column(Float, default=0.2, nullable=False)

    player_attributes = relationship(
        "PlayerAttribute", back_populates="attribute", cascade="all, delete-orphan"
    )


class PlayerAttribute(Base):
    """Association table storing a specific player's progress in an attribute."""

    __tablename__ = "player_attributes"
    __table_args__ = (
        # Prevent duplicate attribute entries for the same player
        UniqueConstraint("player_id", "attribute_id", name="uq_player_attribute"),
    )

    id = Column(Integer, primary_key=True, unique=True)
    player_id = Column(
        Integer,
        ForeignKey("players.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    attribute_id = Column(
        Integer,
        ForeignKey("attributes.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    # Float allows fractional decay (e.g., -0.2) without losing precision
    current_value = Column(Float, default=0.0, nullable=False)
    last_trained_at = Column(DateTime, nullable=True)

    player = relationship("Player", back_populates="player_attributes")
    attribute = relationship("Attribute", back_populates="player_attributes")
