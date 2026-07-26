import json

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException,
    Depends,
)

from sqlalchemy.orm import Session

from backend.database import get_db
from backend.crud import create_generation

from backend.services.edit_service import edit_image

from backend.services.moderation_service import (
    check_prompt,
    ModerationVerdict,
)

from backend.services.watermark_service import add_watermark

from backend.services.budget_service import (
    get_image_cost,
    check_budget,
)

router = APIRouter(
    prefix="/edit",
    tags=["Editing"],
)


@router.post("/")
async def edit(
    prompt: str = Form(...),
    brand_id: str = Form(...),
    image: UploadFile = File(...),
    mask: UploadFile = File(...),
    db: Session = Depends(get_db),
):

    # -----------------------------
    # PROMPT MODERATION
    # -----------------------------

    moderation = check_prompt(prompt)

    score = max(moderation["scores"].values())

    if moderation["verdict"] == ModerationVerdict.BLOCK:

        create_generation(
            db=db,
            prompt=prompt,
            negative_prompt=None,
            preset="Inpainting",
            preset_name="Inpainting",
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
            brand_id=brand_id,
        )

        raise HTTPException(
            status_code=400,
            detail={
                "message": "Prompt blocked",
                "reason": moderation["reason"],
            },
        )

    if moderation["verdict"] == ModerationVerdict.HUMAN_REVIEW:

        create_generation(
            db=db,
            prompt=prompt,
            negative_prompt=None,
            preset="Inpainting",
            preset_name="Inpainting",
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
            brand_id=brand_id,
        )

        return {
            "success": False,
            "status": "human_review",
            "reason": moderation["reason"],
            "moderation_score": score,
        }

    # -----------------------------
    # IMAGE SETTINGS
    # -----------------------------

    model = "gpt-image-1"
    size = "1024x1024"
    quality = "auto"

    cost = get_image_cost(
        model,
        size,
        quality,
    )

    if not check_budget(
        db,
        brand_id,
        cost,
    ):

        raise HTTPException(
            status_code=429,
            detail="Monthly budget exceeded.",
        )

    # -----------------------------
    # SAVE UPLOADED FILES
    # -----------------------------

    image_path = f"uploads/{image.filename}"

    mask_path = f"uploads/{mask.filename}"

    with open(image_path, "wb") as f:
        f.write(await image.read())

    with open(mask_path, "wb") as f:
        f.write(await mask.read())

    # -----------------------------
    # IMAGE EDITING
    # -----------------------------

    edited_image = edit_image(
        image_path,
        mask_path,
        prompt,
    )

    # -----------------------------
    # WATERMARK
    # -----------------------------

    edited_image = add_watermark(
        edited_image,
        "PixelForge AI",
    )

    # -----------------------------
    # SAVE GALLERY RECORD
    # -----------------------------

    create_generation(
        db=db,
        prompt=prompt,
        negative_prompt=None,
        preset="Inpainting",
        preset_name="Inpainting",
        image_path=edited_image,
        moderation_verdict=moderation["verdict"],
        moderation_reason=moderation["reason"],
        moderation_score=score,
        moderation_json=json.dumps(moderation["scores"]),
        cost=cost,
        cost_usd=cost,
        model_name=model,
        image_size=size,
        image_quality=quality,
        brand_id=brand_id,
    )

    return {
        "success": True,
        "image": edited_image,
        "moderation": {
            "verdict": moderation["verdict"],
            "reason": moderation["reason"],
            "score": score,
        },
    }
