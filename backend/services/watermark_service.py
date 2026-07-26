from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def add_watermark(image_path: str, generation_id: str):
    image = Image.open(image_path).convert("RGBA")

    text = f"PixelForge\nAI Generated\nID: {generation_id}"

    overlay = Image.new("RGBA", image.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(overlay)

    width, height = image.size
    position = (width - 250, height - 100)

    font_path = "backend/assets/DejaVuSans.ttf"

    try:
        font = ImageFont.truetype(font_path, 32)
    except Exception:
        font = ImageFont.load_default()

    draw.text(
        position,
        text,
        fill=(255, 255, 255, 180),
        font=font,
    )

    watermarked_image = Image.alpha_composite(image, overlay)

    output_path = Path(image_path).with_name(f"watermarked_{Path(image_path).name}")

    watermarked_image.convert("RGB").save(output_path)

    return str(output_path)
