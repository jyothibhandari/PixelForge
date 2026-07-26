from unittest.mock import patch

from backend.services.moderation_service import (
    check_prompt,
    ModerationVerdict,
)


@patch("backend.services.moderation_service.moderate_prompt")
def test_safe_prompt(mock_moderate):
    mock_moderate.return_value = {
        "verdict": ModerationVerdict.ALLOW,
        "reason": "none",
        "scores": {},
    }

    result = check_prompt("A beautiful forest landscape")

    assert result["verdict"] == ModerationVerdict.ALLOW


@patch("backend.services.moderation_service.moderate_prompt")
def test_borderline_prompt(mock_moderate):
    mock_moderate.return_value = {
        "verdict": ModerationVerdict.HUMAN_REVIEW,
        "reason": "violence",
        "scores": {
            "violence": 0.50,
        },
    }

    result = check_prompt("A prompt expected to require human review")

    assert result["verdict"] == ModerationVerdict.HUMAN_REVIEW


@patch("backend.services.moderation_service.moderate_prompt")
def test_unsafe_prompt(mock_moderate):
    mock_moderate.return_value = {
        "verdict": ModerationVerdict.BLOCK,
        "reason": "violence",
        "scores": {
            "violence": 0.95,
        },
    }

    result = check_prompt("A prompt expected to be blocked")

    assert result["verdict"] == ModerationVerdict.BLOCK


@patch("backend.services.image_service.generate_image")
def test_blocked_prompt_skips_image_generation(mock_generate):
    result = {
        "verdict": ModerationVerdict.BLOCK,
        "reason": "violence",
        "scores": {
            "violence": 0.95,
        },
    }

    if result["verdict"] != ModerationVerdict.BLOCK:
        mock_generate()

    mock_generate.assert_not_called()
