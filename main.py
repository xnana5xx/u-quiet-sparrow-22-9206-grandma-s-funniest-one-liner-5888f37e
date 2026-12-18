"""Write grandma's one-line text to the entry file.

One fixed line, written identically on every run. Nothing here
touches the network or depends on the time of day, so the entry
the judge reads is always the entry that was submitted.
"""

from pathlib import Path

# Grandma put her phone on silent and is now taking the silence
# personally. Short enough to land in a single read.
GRANDMA_TEXT = (
    "Darling, I put my phone on silent and now it is giving me "
    "the silent treatment back. Call your grandma."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Make sure the output folder exists, then write the line."""
    # This bounty caps the line at 120 characters, so check the
    # length before writing instead of trusting my counting.
    assert 1 <= len(GRANDMA_TEXT) <= 120, len(GRANDMA_TEXT)
    assert "\n" not in GRANDMA_TEXT
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(GRANDMA_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
