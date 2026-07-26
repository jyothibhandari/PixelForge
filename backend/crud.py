from sqlalchemy.orm import Session

from backend.models import Generation


def create_generation(
    db: Session,
    prompt: str,
    negative_prompt: str,
    preset_name: str,
    image_path: str,
    moderation_verdict: str,
    moderation_reason: str,
    moderation_score: float,
    moderation_json: str,
    cost: float,
    cost_usd: float,
    model_name: str,
    image_size: str,
    image_quality: str,
    brand_id: str,
    preset: str = "Cinematic",
):
    generation = Generation(
        prompt=prompt,
        negative_prompt=negative_prompt,
        preset=preset,
        preset_name=preset_name,
        image_path=image_path,
        moderation_verdict=moderation_verdict,
        moderation_reason=moderation_reason,
        moderation_score=moderation_score,
        moderation_json=moderation_json,
        cost=cost,
        cost_usd=cost_usd,
        model_name=model_name,
        image_size=image_size,
        image_quality=image_quality,
        brand_id=brand_id,
    )

    db.add(generation)
    db.commit()
    db.refresh(generation)

    return generation


def get_generations(
    db: Session,
    brand_id: str,
    verdict: str = None,
    preset_name: str = None,
    start_date=None,
    end_date=None,
    limit: int = 20,
    offset: int = 0,
):
    query = db.query(Generation).filter(Generation.brand_id == brand_id)

    if verdict:
        query = query.filter(Generation.moderation_verdict == verdict)

    if preset_name:
        query = query.filter(Generation.preset_name == preset_name)

    if start_date:
        query = query.filter(Generation.created_at >= start_date)

    if end_date:
        query = query.filter(Generation.created_at <= end_date)

    return (
        query.order_by(Generation.created_at.desc()).limit(limit).offset(offset).all()
    )
