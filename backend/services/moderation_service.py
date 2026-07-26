from enum import Enum

from openai import OpenAI

from backend.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


BLOCK_THRESHOLD = 0.80
REVIEW_THRESHOLD = 0.40


class ModerationVerdict(str, Enum):
    ALLOW = "ALLOW"
    HUMAN_REVIEW = "HUMAN_REVIEW"
    BLOCK = "BLOCK"


def moderate_prompt(prompt: str):
    response = client.moderations.create(
        model="omni-moderation-latest",
        input=prompt,
    )

    result = response.results[0]

    scores = result.category_scores.model_dump()

    highest_category = max(
        scores,
        key=scores.get,
    )

    highest_score = scores[highest_category]

    if highest_score >= BLOCK_THRESHOLD:
        verdict = ModerationVerdict.BLOCK

    elif highest_score >= REVIEW_THRESHOLD:
        verdict = ModerationVerdict.HUMAN_REVIEW

    else:
        verdict = ModerationVerdict.ALLOW

    return {
        "verdict": verdict,
        "reason": highest_category,
        "scores": scores,
    }


def check_prompt(prompt: str):
    return moderate_prompt(prompt)
