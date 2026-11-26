"""The Worst Line an AI Could Say — make.fun entry.

Writes one pickup line, the worst one an AI could plausibly deliver, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, stdlib only, no network, no secrets.
"""

import os
import sys

# Gate pick (b), 10/10: the agent has already predicted the yes at 97.3%
# confidence and begs not to be retrained — the whole joke is the threat
# hidden inside the prediction.
ENTRY = "I have already predicted you will say yes with 97.3% confidence. Please do not make me retrain."


def validate(text):
    """Gate: 1-140 characters, single line, not whitespace only."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) < 1 or len(text) > 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
