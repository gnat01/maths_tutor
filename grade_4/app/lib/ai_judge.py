from __future__ import annotations

import json
import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except Exception:  # pragma: no cover - fallback when package is absent
    load_dotenv = None


ROOT = Path(__file__).resolve().parents[3]
DOTENV_PATH = ROOT / ".env"

if load_dotenv is not None and DOTENV_PATH.exists():
    load_dotenv(DOTENV_PATH)


def judge_reasoning(problem: dict, submitted_answer: str) -> dict:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {
            "available": False,
            "verdict": "unavailable",
            "score": None,
            "feedback": "AI judge unavailable: no OPENAI_API_KEY configured.",
        }

    try:
        from openai import OpenAI
    except Exception:
        return {
            "available": False,
            "verdict": "unavailable",
            "score": None,
            "feedback": "AI judge unavailable: openai package not installed.",
        }

    client = OpenAI(api_key=api_key)
    model = os.getenv("OPENAI_REASONING_JUDGE_MODEL", "gpt-4.1-mini")

    system_prompt = (
        "You are judging a math explanation written by a bright 8-9 year old child. "
        "Be mathematically strict but age-appropriate. "
        "Reward correct reasoning even if wording is rough. "
        "Do not demand formal proof language. "
        "Return strict JSON with keys: verdict, score, feedback. "
        "verdict must be one of approve, review, revise. "
        "score must be an integer from 0 to 4. "
        "feedback must be one short sentence."
    )

    user_prompt = f"""
Problem:
{problem.get("prompt", "")}

Reference answer:
{problem.get("correct_answer", "")}

Reference full solution:
{problem.get("full_solution", "")}

Student answer:
{submitted_answer}

Rubric:
- approve: mathematically correct and clear enough for this age
- review: likely correct but still somewhat ambiguous
- revise: incorrect, incomplete, or missing the key idea
"""

    try:
        response = client.chat.completions.create(
            model=model,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0,
        )
        payload = json.loads(response.choices[0].message.content)
        verdict = payload.get("verdict", "review")
        score = payload.get("score", 2)
        feedback = payload.get("feedback", "Reasoning reviewed.")
        if verdict not in {"approve", "review", "revise"}:
            verdict = "review"
        if not isinstance(score, int):
            try:
                score = int(score)
            except Exception:
                score = 2
        score = max(0, min(4, score))
        return {
            "available": True,
            "verdict": verdict,
            "score": score,
            "feedback": feedback,
        }
    except Exception as exc:
        return {
            "available": False,
            "verdict": "unavailable",
            "score": None,
            "feedback": f"AI judge unavailable: {exc}",
        }
