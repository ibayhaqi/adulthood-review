"""Tests for the adulthood review entry."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / "main.py"

EXPECTED = (
    "Adulthood is performing your car's mystery rattle for a mechanic, "
    "sound effects and all, then watching the car behave perfectly "
    "the moment he listens."
)


def run_entry(tmp_path: Path) -> str:
    out = tmp_path / "entry.txt"
    env = dict(os.environ)
    env["ENTRY_OUTPUT"] = str(out)
    result = subprocess.run(
        [sys.executable, str(MAIN)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert out.exists(), "entry file was not created"
    return out.read_text(encoding="utf-8")


def test_review_length(tmp_path):
    text = run_entry(tmp_path)
    assert 1 <= len(text) <= 240, f"length {len(text)} out of range 1-240"


def test_review_single_sentence(tmp_path):
    text = run_entry(tmp_path).strip()
    # One sentence: exactly one terminal period at the end, no internal sentence breaks.
    assert text.endswith("."), "review must end with a period"
    body = text[:-1]
    assert "." not in body, "review must be a single sentence"
    assert "!" not in text and "?" not in text, "review must be a single declarative sentence"


def test_review_non_whitespace(tmp_path):
    text = run_entry(tmp_path)
    assert text.strip(), "review must not be empty or whitespace only"


def test_review_exact_text(tmp_path):
    text = run_entry(tmp_path)
    assert text == EXPECTED
