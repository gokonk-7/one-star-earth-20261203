#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes a single two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

The review is a constant: the program is deterministic, reads nothing from
outside the repository, and uses no network.
"""

import os

REVIEW = (
    "Checkout is at eleven in the morning, which the staff called generous, "
    "although my shuttle landed at 3am. "
    "One star; I have been evicted more politely by an airlock."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 250


def main() -> None:
    text = REVIEW.strip()

    # Gate: UTF-8 text, 1 to 250 characters, not only whitespace.
    if not text:
        raise SystemExit("entry is blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    text.encode("utf-8")  # raises if not valid UTF-8

    # At most two sentences (periods are the only sentence terminators used).
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) > 2:
        raise SystemExit(f"entry has {len(sentences)} sentences, max is 2")

    # Gate: the review must end with a period — a verdict, not a fragment.
    if not text.endswith("."):
        raise SystemExit("entry must end with a period")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Verify: re-read what was written and confirm it is exactly the review.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("verification failed: written entry differs from review")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH} (verified)")


if __name__ == "__main__":
    main()
