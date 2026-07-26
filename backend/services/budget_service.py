from datetime import datetime, timezone

from sqlalchemy.orm import Session

from backend.models import Generation
from backend.config import settings

PRICE_TABLE = {
    ("gpt-image-1", "1024x1024", "auto"): 0.04,
    ("gpt-image-1", "1024x1024", "hd"): 0.08,
}


def get_image_cost(model, size, quality):
    return PRICE_TABLE.get((model, size, quality), 0.04)


def get_monthly_spend(db: Session, brand_id: str):
    now = datetime.now(timezone.utc)

    records = db.query(Generation).filter(Generation.brand_id == brand_id).all()

    total = 0

    for item in records:
        if item.created_at.month == now.month and item.created_at.year == now.year:
            total += item.cost

    return total


def check_budget(db, brand_id, new_cost):
    current_spend = get_monthly_spend(db, brand_id)

    if current_spend + new_cost > settings.MONTHLY_BUDGET:
        return False

    return True
