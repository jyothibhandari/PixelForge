import requests
import os

API_URL = os.getenv(
    "PIXELFORGE_API_URL",
    "http://backend:8000",
)

DISPLAY_API_URL = os.getenv(
    "DISPLAY_API_URL",
    "http://localhost:8001",
)


def get_presets():
    response = requests.get(f"{API_URL}/presets/")
    return response.json()


def generate_image(data):

    print("Calling:", f"{API_URL}/generate/")
    print("Payload:", data)

    response = requests.post(
        f"{API_URL}/generate/",
        json=data,
        timeout=30,
    )

    print("Status:", response.status_code)
    print("Body:", response.text)

    return response


def get_gallery():
    response = requests.get(f"{API_URL}/gallery/")
    return response.json()


def get_budget(brand):
    response = requests.get(f"{API_URL}/budget/{brand}")
    return response.json()
