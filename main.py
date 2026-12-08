"""Entry for make.fun's "Prediction: Solana's Lowest Price in the Next 24 Hours" bounty.

Writes one line — a single predicted lowest SOL price in USD for the next
24 hours, plus a few words of reasoning — to /output/entry.txt.
"""

import os

PRICE = "$57.40"  # the single predicted lowest SOL price, in USD
REASON = (
    "the 17% weekly slide cracks the $58.62 low "
    "as quantum-fear selling keeps bleeding"
)

LINE = f"SOL bottoms at {PRICE} \u2014 {REASON}."

MAX_CHARS = 180  # the bounty's per-entry character limit


def entry_text() -> str:
    """The single line this program writes."""
    return LINE


def main() -> None:
    line = entry_text()
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    if "\n" in line or line != line.strip() or not line.strip():
        raise SystemExit("entry must be a single non-empty line")
    if line.count("$") != 2 or PRICE not in line:
        raise SystemExit("entry must name exactly one predicted price")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
