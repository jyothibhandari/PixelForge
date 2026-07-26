from pathlib import Path
from PIL import Image

from backend.services.watermark_service import add_watermark


def test_watermark():
    uploads = Path("uploads")
    uploads.mkdir(exist_ok=True)

    input_image = uploads / "test_input.png"

    image = Image.new("RGB", (512, 512), color="blue")
    image.save(input_image)

    result = add_watermark(str(input_image), "83af72")

    output_image = Path(result)

    assert output_image.exists()
    assert output_image.name == "watermarked_test_input.png"

    # Cleanup
    input_image.unlink()
    output_image.unlink()
