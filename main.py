"""Entry generator for "One Emoji for Your Wallet Today" (make.fun).

Writes exactly one emoji, and nothing else, to /output/entry.txt.
Deterministic: no input, no randomness, no clock, no network.
No trailing newline: the file holds a single emoji character.
"""

from pathlib import Path

# U+1F573 HOLE: the wallet, today, is a hole. Exactly one code point,
# no variation selector, no newline, no other text.
ENTRY = "\U0001F573"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
