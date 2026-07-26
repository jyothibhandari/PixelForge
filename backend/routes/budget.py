from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.services.budget_service import get_monthly_spend

router = APIRouter(
    prefix="/budget",
    tags=["Budget"],
)


@router.get("/{brand_id}")
def budget(
    brand_id: str,
    db: Session = Depends(get_db),
):
    return {
        "brand": brand_id,
        "monthly_spend": get_monthly_spend(
            db,
            brand_id,
        ),
    }
