from datetime import datetime, timedelta, UTC

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.main import app
from backend.database import get_db, Base, engine, SessionLocal
from backend.models import Generation

client = TestClient(app)


# -----------------------------
# Test Database Setup
# -----------------------------

Base.metadata.create_all(bind=engine)


def override_get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


# -----------------------------
# Helpers
# -----------------------------


def create_generation(
    db,
    brand_id="brand_a",
    created_at=None,
):

    generation = Generation(
        prompt="Test prompt",
        negative_prompt=None,
        preset="test",
        preset_name="Inpainting",
        image_path="images/test.png",
        moderation_verdict="ALLOW",
        moderation_reason="",
        moderation_score=0.1,
        moderation_json="{}",
        model_name="gpt-image-1",
        image_size="1024x1024",
        image_quality="auto",
        cost=0.05,
        cost_usd=0.05,
        brand_id=brand_id,
        created_at=created_at,
    )

    db.add(generation)

    db.commit()

    db.refresh(generation)

    return generation


# -----------------------------
# Tests
# -----------------------------


def test_gallery_latest_first():

    db = next(override_get_db())

    older = create_generation(
        db,
        created_at=datetime.now(UTC) - timedelta(days=1),
    )

    newer = create_generation(
        db,
        created_at=datetime.now(UTC),
    )

    response = client.get(
        "/gallery/",
        params={"brand_id": "brand_a"},
    )

    assert response.status_code == 200

    rows = response.json()

    assert rows[0]["created_at"] > rows[1]["created_at"]


def test_gallery_limit_parameter():

    db = next(override_get_db())

    for _ in range(10):

        create_generation(
            db,
            brand_id="limit_brand",
        )

    response = client.get(
        "/gallery/",
        params={
            "brand_id": "limit_brand",
            "limit": 5,
        },
    )

    assert response.status_code == 200

    assert len(response.json()) == 5


def test_gallery_brand_filter():

    db = next(override_get_db())

    create_generation(
        db,
        brand_id="brand_a",
    )

    create_generation(
        db,
        brand_id="brand_b",
    )

    response = client.get(
        "/gallery/",
        params={"brand_id": "brand_a"},
    )

    assert response.status_code == 200

    rows = response.json()

    assert all(row["brand_id"] == "brand_a" for row in rows)


def test_gallery_metadata_presence():

    db = next(override_get_db())

    create_generation(
        db,
        brand_id="metadata_brand",
    )

    response = client.get(
        "/gallery/",
        params={"brand_id": "metadata_brand"},
    )

    assert response.status_code == 200

    rows = response.json()

    assert len(rows) > 0

    required_fields = [
        "cost_usd",
        "verdict",
        "prompt",
        "image_url",
        "created_at",
    ]

    for item in rows:

        for field in required_fields:

            assert field in item
