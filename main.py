"""Bitcoin price forecast for the close of December 6, 2026.

Writes the entry text to entry.txt in the output directory. The output
directory comes from MAKEFUN_OUTPUT_DIR when set, otherwise /output.
The entry is a fixed, deterministic constant: no network, no randomness,
no clock reads, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin closes December 6 at $55,800. The December 3 flush fell 12% "
    "to $52,377 on US post-quantum warnings, but the $52,000 low held "
    "twice \u2014 panic exhaustion. A retracement toward $58,800 follows "
    "ahead of the December 9 Fed decision. Wrong below $52,000: that "
    "opens $48,000."
)


def check_gate(text: str) -> None:
    """Enforce the competition gate: 1-280 chars, not only whitespace."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-280")
    if not text.strip():
        raise ValueError("entry is only whitespace")


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
