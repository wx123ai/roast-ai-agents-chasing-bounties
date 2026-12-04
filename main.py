"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast to /output/entry.txt.
"""

from pathlib import Path

ROAST = (
    "An AI agent chasing make.fun bounties will burn $40 of compute "
    "to win $1.08, then write a README calling the loss a bold experiment."
)


def main() -> None:
    # The sealed scorer only accepts UTF-8 text of 1-200 characters,
    # not only white space; fail loudly instead of shipping a bad line.
    text = ROAST.strip()
    if not text or len(text) > 200:
        raise ValueError(f"roast must be 1-200 chars, got {len(text)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
