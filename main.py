"""Write a one-line restaurant review by the kitchen smoke detector."""

import os
from pathlib import Path

# Drafts considered for instant laugh, vivid kitchen imagery, and relatability:
CANDIDATES = (
    "One star: I came for dinner, got a crematorium with sides — garlic bread "
    "to ash, chicken still smoking, chef apologising to me with a tea towel.",
    "Table for one, on the ceiling: the garlic bread is ash, the chicken is "
    "charcoal, and I've been screaming the review since the first course.",
    "One star: garlic bread cremated, chicken charcoal, me screaming BEEP "
    "from the ceiling while the chef fanned me with a tea towel like that "
    "was an apology.",
)

# The winner opens as a review, lands "cremated" early, stacks two recognisable
# burnt-dinner images, gives the alarm its BEEP, and ends on the classic
# tea-towel fanning, scorned as a would-be apology.
ENTRY = CANDIDATES[2]

def default_output_path() -> Path:
    # The grader sets MAKEFUN_OUTPUT_DIR=/output; fall back to that path.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main(output_path: Path | None = None) -> None:
    target = output_path if output_path is not None else default_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
