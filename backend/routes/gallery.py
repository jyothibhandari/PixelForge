from typing import Optional
from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.crud import get_generations
from backend.schemas import GalleryItem

router = APIRouter(
    prefix="/gallery",
    tags=["Gallery"],
)


@router.get("/", response_model=list[GalleryItem])
async def gallery(
    brand_id: str,
    verdict: Optional[str] = None,
    preset_name: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    limit: int = 20,
    offset: int = 0,
    db: Session = Depends(get_db),
):

    generations = get_generations(
        db=db,
        brand_id=brand_id,
        verdict=verdict,
        preset_name=preset_name,
        start_date=start_date,
        end_date=end_date,
        limit=limit,
        offset=offset,
    )

    return [
        GalleryItem(
            id=item.id,
            prompt=item.prompt,
            negative_prompt=item.negative_prompt,
            preset_name=item.preset_name,
            image_url=item.image_path,
            verdict=item.moderation_verdict,
            moderation_score=item.moderation_score,
            model_name=item.model_name,
            image_size=item.image_size,
            image_quality=item.image_quality,
            cost_usd=item.cost_usd,
            brand_id=item.brand_id,
            created_at=item.created_at,
        )
        for item in generations
    ]
