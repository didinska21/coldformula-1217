"""The cold-email subject line formula, with one filled example."""

from pathlib import Path

# Promise versus evidence: the formula names the gap between
# what they advertise and what it is quietly costing them.
FORMULA = (
    "Formula: [Name], [your promise] — but [specific evidence] "
    "is costing you [number]. "
)
EXAMPLE = (
    "Example: Tom, same-day quotes — but your 3-day reply time "
    "cost 41 leads in May."
)


def entry_text() -> str:
    """Return the formula plus its filled example."""
    return FORMULA + EXAMPLE


def main() -> None:
    """Write the entry to /output/entry.txt, with no trailing newline."""
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    entry.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
