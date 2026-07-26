from openai import OpenAI
from backend.config import settings
import base64
import uuid
import os

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def edit_image(
    image_path,
    mask_path,
    prompt,
    size="1024x1024",
    quality="high",
):
    with open(image_path, "rb") as image_file, open(mask_path, "rb") as mask_file:

        response = client.images.edit(
            model="gpt-image-1",
            image=image_file,
            mask=mask_file,
            prompt=prompt,
            size=size,
            quality=quality,
        )

    image_data = response.data[0].b64_json

    image_bytes = base64.b64decode(image_data)

    filename = f"{uuid.uuid4()}.png"

    output = os.path.join("uploads", filename)

    with open(output, "wb") as f:
        f.write(image_bytes)

    return output
