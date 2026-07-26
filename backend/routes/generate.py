import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.schemas import GenerateRequest, GenerateResponse

from backend.crud import create_generation

from backend.models import StylePreset
from sqlalchemy import func

from backend.services.moderation_service import (
    check_prompt,
    ModerationVerdict,
)

from backend.services.prompt_service import build_prompt
from backend.services.image_service import generate_image
from backend.services.watermark_service import add_watermark

from backend.services.budget_service import (
    get_image_cost,
    check_budget,
)

from backend.metrics import (
    generation_count,
    image_cost,
)

router = APIRouter(
    prefix="/generate",
    tags=["Image Generation"],
)


@router.post("/", response_model=GenerateResponse)
def generate(
    request: GenerateRequest,
    db: Session = Depends(get_db),
):

    moderation = check_prompt(request.prompt)

    score = max(moderation["scores"].values())

    # -----------------------------
    # BLOCK
    # -----------------------------

    if moderation["verdict"] == ModerationVerdict.BLOCK:

        create_generation(
            db=db,
            prompt=request.prompt,
            negative_prompt=request.negative_prompt or "",
            preset=request.preset or "",
            # preset_name=request.preset or "",
            preset_name=(
                request.preset.strip()
                if request.preset and request.preset.strip()
                else "Cinematic"
            ),
            image_path="",
            moderation_verdict=moderation["verdict"],
            moderation_reason=moderation["reason"],
            moderation_score=score,
            moderation_json=json.dumps(moderation["scores"]),
            cost=0,
            cost_usd=0,
            model_name="",
            image_size="",
            image_quality="",
            brand_id=request.brand_id,
        )

        raise HTTPException(
            status_code=400,
            detail={
                "message": "Prompt blocked",
                "reason": moderation["reason"],
            },
        )

    # -----------------------------
    # HUMAN REVIEW
    # -----------------------------

    if moderation["verdict"] == ModerationVerdict.HUMAN_REVIEW:

        create_generation(
            db=db,
            prompt=request.prompt,
            negative_prompt=request.negative_prompt or "",
            preset=request.preset or "",
            preset_name=request.preset or "",
            image_path="",
            moderation_verdict=moderation["verdict"],
            moderation_reason=moderation["reason"],
            moderation_score=score,
            moderation_json=json.dumps(moderation["scores"]),
            cost=0,
            cost_usd=0,
            model_name="",
            image_size="",
            image_quality="",
            brand_id=request.brand_id,
        )

        return {
            "success": False,
            "message": "Human review required",
            "moderation": moderation,
        }

    # -----------------------------
    # IMAGE CONFIG
    # -----------------------------

    model = "gpt-image-1"
    size = "1024x1024"
    quality = "auto"

    # -----------------------------
    # BUDGET
    # -----------------------------

    cost = get_image_cost(
        model,
        size,
        quality,
    )

    if not check_budget(
        db,
        request.brand_id,
        cost,
    ):
        raise HTTPException(
            status_code=429,
            detail="Monthly budget exceeded.",
        )

    # -----------------------------
    # PRESET
    # -----------------------------

    selected_preset = (
        db.query(StylePreset)
        .filter(func.lower(StylePreset.name) == request.preset.lower())
        .first()
    )

    if not selected_preset:

        return GenerateResponse(
            success=False,
            message="Preset not found",
            moderation="ERROR",
        )

    # -----------------------------
    # BUILD PROMPT
    # -----------------------------

    final_prompt = build_prompt(
        request.prompt,
        selected_preset,
    )

    # -----------------------------
    # GENERATE IMAGE
    # -----------------------------
    try:
        image_result = generate_image(
            prompt=final_prompt,
            negative_prompt=request.negative_prompt or "",
            size=size,
            quality=quality,
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Image generation failed: {str(e)}",
        )

    # -----------------------------
    # WATERMARK
    # -----------------------------

    image_path = add_watermark(
        image_result["filepath"],
        "PixelForge AI",
    )

    # -----------------------------
    # METRICS
    # -----------------------------

    generation_count.inc()
    image_cost.inc(cost)

    # -----------------------------
    # SAVE GALLERY RECORD
    # -----------------------------

    create_generation(
        db=db,
        prompt=final_prompt,
        negative_prompt=request.negative_prompt or "",
        preset=request.preset or "",
        preset_name=selected_preset.name,
        image_path=image_path,
        moderation_verdict=moderation["verdict"],
        moderation_reason=moderation["reason"],
        moderation_score=score,
        moderation_json=json.dumps(moderation["scores"]),
        cost=cost,
        cost_usd=cost,
        model_name=model,
        image_size=size,
        image_quality=quality,
        brand_id=request.brand_id,
    )

    return GenerateResponse(
        success=True,
        message="Image generated successfully",
        image_path=f"/uploads/{image_result['filename']}",
        moderation="ALLOW",
    )
