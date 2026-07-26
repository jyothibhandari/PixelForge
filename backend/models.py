from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime
from datetime import datetime, timezone
from sqlalchemy import Text
from sqlalchemy.sql import func

from backend.database import Base


class Generation(Base):
    __tablename__ = "generations"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    # Prompt data
    prompt = Column(
        String,
        nullable=False,
    )

    negative_prompt = Column(
        String,
        nullable=True,
    )

    # Preset information
    preset = Column(
        String,
        nullable=True,
    )

    preset_name = Column(
        String,
        nullable=True,
    )

    # Image information
    image_path = Column(
        String,
        nullable=True,
    )

    model_name = Column(
        String,
        nullable=True,
    )

    image_size = Column(
        String,
        nullable=True,
    )

    image_quality = Column(
        String,
        nullable=True,
    )

    # Moderation information
    moderation_verdict = Column(
        String,
        nullable=True,
    )

    moderation_reason = Column(
        String,
        nullable=True,
    )

    moderation_score = Column(
        Float,
        nullable=True,
    )

    moderation_json = Column(
        Text,
        nullable=True,
    )

    # Cost tracking
    cost = Column(
        Float,
        default=0,
    )

    cost_usd = Column(
        Float,
        nullable=False,
        default=0,
    )

    # Tenant / brand
    brand_id = Column(
        String,
        nullable=False,
        index=True,
    )

    # Timestamp
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
        index=True,
    )


class StylePreset(Base):
    __tablename__ = "style_presets"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    name = Column(
        String,
        unique=True,
        nullable=False,
        index=True,
    )

    prefix = Column(
        Text,
        nullable=False,
    )

    negative_prompt = Column(
        Text,
        nullable=True,
    )

    quality = Column(
        String,
        nullable=False,
        default="auto",
    )

    size = Column(
        String,
        nullable=False,
        default="1024x1024",
    )
