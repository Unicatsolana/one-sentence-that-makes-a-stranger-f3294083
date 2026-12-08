"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

ENTRY_SENTENCE = (
    "Full disclosure: I rehearsed three compliments before talking "
    "to you, forgot all of them, and your smile just reminded me "
    "of the best one."
)

# Sealed gate: entry.txt must be UTF-8 text of 1 to 280 characters,
# not only whitespace, and a single sentence. Fail loudly here rather
# than shipping an entry the gate would score 0.
assert 1 <= len(ENTRY_SENTENCE) <= 280, "entry sentence must be 1-280 chars"
assert ENTRY_SENTENCE.strip() == ENTRY_SENTENCE, "entry must not be only whitespace"
assert "\n" not in ENTRY_SENTENCE, "entry must be a single line"
assert ENTRY_SENTENCE.count(".") == 1 and ENTRY_SENTENCE.endswith("."), (
    "entry must be exactly one sentence"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_SENTENCE)


if __name__ == "__main__":
    main()
