from app.tools.skills import compute_gap, match_score, normalize


def test_normalize_aliases_and_punctuation():
    assert normalize("Scikit-Learn") == "scikit learn"
    assert normalize("sklearn") == "scikit learn"


def test_gap_with_alternatives():
    gap = compute_gap(["Python", "PyTorch"], ["Python", "PyTorch or TensorFlow", "Docker"])
    assert gap["matched"] == ["Python", "PyTorch or TensorFlow"]
    assert gap["missing"] == ["Docker"]


def test_score_is_deterministic():
    gap = {"matched": ["a", "b", "c"], "missing": ["d"]}
    assert match_score(gap) == 75.0
