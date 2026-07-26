import base64
import os
import uuid

from openai import OpenAI

from backend.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def generate_image(prompt, negative_prompt, size, quality):

    if negative_prompt:
        prompt = f"""{prompt}

Avoid:
{negative_prompt}
"""

    response = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size=size,
        quality=quality,
    )

    image_base64 = response.data[0].b64_json

    image_bytes = base64.b64decode(image_base64)

    os.makedirs("uploads", exist_ok=True)

    filename = f"{uuid.uuid4()}.png"
    filepath = os.path.join("uploads", filename)

    with open(filepath, "wb") as file:
        file.write(image_bytes)

    return {
        "filename": filename,
        "filepath": filepath,
    }
