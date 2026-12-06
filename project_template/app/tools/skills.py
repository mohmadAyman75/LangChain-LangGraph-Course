"""Plain Python skill helpers. No LLM: fast, free and easy to test."""

import difflib
import re

ALIASES = {"sklearn": "scikit learn", "torch": "pytorch", "k8s": "kubernetes", "powerbi": "power bi"}


def normalize(skill: str) -> str:
    """'Scikit-Learn' -> 'scikit learn', 'sklearn' -> 'scikit learn'."""
    s = re.sub(r"\s+", " ", re.sub(r"[-_./]", " ", skill.lower())).strip()
    return ALIASES.get(s, s)


def has_skill(requirement: str, cv_skills: set[str]) -> bool:
    """'PyTorch or TensorFlow' is matched if the CV has one of them."""
    for option in re.split(r"\bor\b|/", requirement):
        option = normalize(option)
        if option in cv_skills or difflib.get_close_matches(option, cv_skills, n=1, cutoff=0.85):
            return True
    return False


def compute_gap(cv_skills: list[str], must_have: list[str]) -> dict:
    normalized = {normalize(s) for s in cv_skills}
    return {
        "matched": [r for r in must_have if has_skill(r, normalized)],
        "missing": [r for r in must_have if not has_skill(r, normalized)],
    }


def match_score(gap: dict) -> float:
    total = len(gap["matched"]) + len(gap["missing"])
    return round(100 * len(gap["matched"]) / max(total, 1), 1)
