from pydantic import BaseModel, ConfigDict
from typing import Optional, Any
from datetime import datetime


class GenerateRequest(BaseModel):
    prompt: str
    negative_prompt: Optional[str] = None
    preset: Optional[str] = None
    brand_id: str = "PixelForge"


class GenerateResponse(BaseModel):
    success: bool
    message: str
    image_path: Optional[str] = None
    moderation: Optional[Any] = None


class GenerationResponse(BaseModel):
    image_url: str
    verdict: str
    reason: str
    moderation_score: float


class PresetCreate(BaseModel):
    name: str
    prefix: str
    negative_prompt: str
    quality: str = "auto"
    size: str = "1024x1024"


class PresetResponse(BaseModel):
    id: int
    name: str
    prefix: str
    negative_prompt: str
    quality: str
    size: str

    model_config = ConfigDict(
        from_attributes=True,
    )


class GalleryItem(BaseModel):
    id: int

    prompt: str
    negative_prompt: Optional[str] = None

    preset_name: Optional[str] = None

    image_url: str

    verdict: str
    moderation_score: float

    model_name: Optional[str] = None
    image_size: Optional[str] = None
    image_quality: Optional[str] = None

    cost_usd: float

    brand_id: str

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )
