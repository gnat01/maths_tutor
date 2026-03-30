from __future__ import annotations

from pathlib import Path
from fractions import Fraction
import re
import yaml

ROOT = Path(__file__).resolve().parents[2]
CONTENT_ROOT = ROOT / 'content' / 'topics'
EXTRA_PROBLEMS_ROOT = ROOT / 'extra_problems'


def load_problems() -> list[dict]:
    problems: list[dict] = []
    paths = sorted(CONTENT_ROOT.rglob('*.yaml'))
    if EXTRA_PROBLEMS_ROOT.exists():
        paths.extend(sorted(EXTRA_PROBLEMS_ROOT.rglob('*.yaml')))

    seen_ids: set[str] = set()
    for path in paths:
        with path.open() as f:
            data = yaml.safe_load(f) or {}
        if isinstance(data, dict) and 'problems' in data:
            for problem in data['problems']:
                problem_id = problem.get("id")
                if problem_id and problem_id not in seen_ids:
                    problems.append(problem)
                    seen_ids.add(problem_id)
    return problems


def grouped_topics() -> dict[str, list[dict]]:
    topics: dict[str, list[dict]] = {}
    for problem in load_problems():
        topics.setdefault(problem['topic'], []).append(problem)
    return topics


def problem_map() -> dict[str, dict]:
    return {problem["id"]: problem for problem in load_problems()}


def get_problem(problem_id: str) -> dict | None:
    return problem_map().get(problem_id)


def ordered_problem_ids() -> list[str]:
    return [problem["id"] for problem in load_problems()]


def problem_neighbors(problem_id: str) -> tuple[str | None, str | None]:
    ids = ordered_problem_ids()
    if problem_id not in ids:
        return None, None
    idx = ids.index(problem_id)
    prev_id = ids[idx - 1] if idx > 0 else None
    next_id = ids[idx + 1] if idx < len(ids) - 1 else None
    return prev_id, next_id


def normalize_text(text: str) -> str:
    text = text.lower().strip()
    text = text.replace("×", " x ")
    text = text.replace("*", " x ")
    text = text.replace("=", " = ")
    text = re.sub(r"[^a-z0-9/=+\-x ]+", " ", text)
    return " ".join(text.split())


def evaluate_answer(problem: dict, submitted: str) -> tuple[bool, str]:
    answer_type = problem.get("answer_type", "free_text")
    correct = str(problem.get("correct_answer", "")).strip()
    full_solution = str(problem.get("full_solution", "")).strip()
    submitted = submitted.strip()
    if not submitted:
        return False, "No answer submitted."

    try:
        if answer_type == "integer":
            submitted_value = float(submitted)
            correct_value = float(correct)
            ok = abs(submitted_value - correct_value) <= 1e-9
            return ok, "Correct." if ok else "Not quite right."
        if answer_type == "fraction":
            correct_fraction = Fraction(correct)
            try:
                submitted_fraction = Fraction(submitted)
                ok = submitted_fraction == correct_fraction
                if ok:
                    return True, "Correct."
            except Exception:
                pass

            try:
                submitted_float = float(submitted)
                correct_float = float(correct_fraction)
                ok = abs(submitted_float - correct_float) <= 1e-3
                return ok, "Correct." if ok else "Not quite right."
            except Exception:
                return False, "Could not parse that answer."
    except Exception:
        return False, "Could not parse that answer."

    submitted_norm = normalize_text(submitted)
    correct_norm = normalize_text(correct)
    full_solution_norm = normalize_text(full_solution)
    if submitted_norm == correct_norm:
        return True, "Strong match."
    if full_solution_norm and submitted_norm == full_solution_norm:
        return True, "Strong match."
    if correct_norm and correct_norm in submitted_norm:
        return True, "Strong match."
    if full_solution_norm and full_solution_norm in submitted_norm:
        return True, "Strong match."

    reference = full_solution_norm if len(full_solution_norm) > len(correct_norm) else correct_norm
    keywords = [w for w in reference.replace(",", " ").replace(".", " ").split() if len(w) > 2]
    matched = sum(1 for w in set(keywords) if w in submitted_norm)
    threshold = max(2, len(set(keywords)) // 3) if keywords else 1
    ok = matched >= threshold
    return ok, "Reasoning looks plausible." if ok else "Reasoning does not yet contain enough of the key idea."
