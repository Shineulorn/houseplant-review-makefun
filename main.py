"""Your houseplant files your annual performance review."""

from pathlib import Path

# Attendance noted; remorse is not irrigation.
REVIEW = (
    "Watered 14 times, 11 of them apologetically. Verdict: "
    "well-meaning, chronically absent, retain but monitor."
)
CAP = 200


def review() -> None:
    assert 1 <= len(REVIEW) <= CAP, len(REVIEW)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    review()
