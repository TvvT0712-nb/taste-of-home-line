import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import CANDIDATES, best, score


def test_pool_size():
    assert len(CANDIDATES) == 12


def test_every_line_mentions_home_or_family():
    for line in CANDIDATES:
        low = line.lower()
        assert any(w in low for w in ("mother", "father", "grand", "dad",
                                       "uncle", "sister", "home", "kitchen"))


def test_winner_is_in_pool_and_unique():
    assert best() in CANDIDATES
    assert CANDIDATES.count(best()) == 1


def test_winner_has_a_trick():
    assert "trick" in best().lower() or "secret" in best().lower()


def test_scores_are_deterministic():
    assert [score(c) for c in CANDIDATES] == [score(c) for c in CANDIDATES]


def test_lines_are_one_sentence_each():
    for line in CANDIDATES:
        assert line.endswith(".")
        assert line.count(". ") == 0
