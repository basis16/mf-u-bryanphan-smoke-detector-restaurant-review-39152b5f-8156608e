"""Write a one-line restaurant review by the kitchen smoke detector."""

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

OUTPUT_PATH = Path("/output/entry.txt")


def main(output_path: Path = OUTPUT_PATH) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
