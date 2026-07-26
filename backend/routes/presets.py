from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import StylePreset
from backend.schemas import PresetResponse

router = APIRouter(
    prefix="/presets",
    tags=["Presets"],
)


@router.get(
    "/",
    response_model=list[PresetResponse],
)
def get_presets(db: Session = Depends(get_db)):
    return db.query(StylePreset).all()
