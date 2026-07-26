from sqlalchemy.orm import Session
from backend.models import StylePreset

DEFAULT_PRESETS = [
    {
        "name": "Cinematic",
        "prefix": "cinematic lighting, movie scene, dramatic atmosphere",
        "negative_prompt": "blurry, low quality, distorted",
        "quality": "hd",
        "size": "1024x1024",
    },
    {
        "name": "Product Photography",
        "prefix": "professional studio photography, clean background, commercial lighting",
        "negative_prompt": "noise, blur, bad composition",
        "quality": "hd",
        "size": "1024x1024",
    },
    {
        "name": "Anime",
        "prefix": "anime illustration, detailed artwork, vibrant colors",
        "negative_prompt": "realistic, blurry, low detail",
        "quality": "standard",
        "size": "1024x1024",
    },
]


def create_default_presets(db: Session):
    existing = db.query(StylePreset).count()

    if existing > 0:
        return

    for preset in DEFAULT_PRESETS:
        db.add(StylePreset(**preset))

    db.commit()
