from backend.database import SessionLocal
from backend.services.budget_service import check_budget


def test_budget_limit():
    db = SessionLocal()

    try:
        result = check_budget(
            db,
            "PixelForge",
            0.04,
        )

        assert isinstance(result, bool)

    finally:
        db.close()
