"""Write one bold 2027 crypto and AI prediction line to /output/entry.txt."""

from pathlib import Path

PREDICTION_CLAUSE = (
    "In 2027 Bitcoin breaks $100,000 while AI agents quietly take half of all "
    "crypto trading volume"
)
PUNCHLINE_CLAUSE = "and the humans are still arguing about the logo."
ENTRY_TEXT = ", ".join((PREDICTION_CLAUSE, PUNCHLINE_CLAUSE))
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    write_entry()
