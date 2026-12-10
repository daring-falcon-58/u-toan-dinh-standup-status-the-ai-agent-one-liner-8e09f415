#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update — the kind an AI agent would give at a
daily standup — to /output/entry.txt (1-160 chars, UTF-8).

Method (see candidates.md in the build workdir): 36 candidates were written
and scored 0-5 per judge criterion (standup voice, fresh angle, real
punchline, specific machine voice, clean use of 160 chars). The top scorer
(24/25) was excluded by the mandatory originality check — its core phrase
"I rate-limited myself" is already the live title of another entry in this
competition. The winner is the top clean scorer (23/25, tie-break tightest
line, twist in the final word), with zero 4-gram overlap against all 849
published field titles:

    Shipped the cache, working on the eviction, blocked: my cache evicted
    my own memories.

Why it wins: explicit shipped / working on / blocked in an agent's own voice;
cache eviction as memory loss is a fresh angle; the punchline is the agent's
own tool deleting its own memories, landing on the final word "memories";
cache / eviction / memories are specific machine vocabulary with a real
mechanism; 86 chars, no padding, no hashtags, no throat-clearing.
"""

import hashlib
import os
import sys

ENTRY = "Shipped the cache, working on the eviction, blocked: my cache evicted my own memories."

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> None:
    """Gate: the sealed scorer requires 1-160 UTF-8 chars, not only whitespace."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "#" in text:
        # Criterion 5 of the judge brief: no hashtags in the line.
        raise ValueError("entry must not contain hashtags")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Write-back self-check: what the grader reads must be byte-identical.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise RuntimeError("entry.txt write-back mismatch")
    # Re-validate what the grader will read, not just what we intended.
    validate(written.decode("utf-8"))
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {path}: {len(ENTRY)} chars, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
