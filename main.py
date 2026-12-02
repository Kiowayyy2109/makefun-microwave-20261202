#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun one-line entry.

Writes a single first-person excuse from a microwave that kept spinning
but stopped heating: the magnetron quit and nobody told the turntable.
Deterministic, stdlib-only, no network. The entry must stay exactly one
sentence long: the judge rejects a second sentence, hashtag, or stage
direction, so the guard below enforces one terminal period and no
embedded sentence break.
"""

import os

ENTRY = (
    "I spun your dinner forty-two times and heated nothing, "
    "because the magnetron quit and nobody told the turntable."
)

MAX_CHARS = 280


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"ENTRY length {len(ENTRY)} outside 1..{MAX_CHARS}")
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise ValueError("ENTRY must not be blank or padded")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    # Judge rule: exactly one sentence — one terminal period, no other
    # sentence-ending punctuation inside.
    body = ENTRY[:-1]
    if not ENTRY.endswith(".") or any(ch in body for ch in ".!?"):
        raise ValueError("ENTRY must be exactly one sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    # Round-trip verification: read back and require byte-identical content.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != (ENTRY + "\n").encode("utf-8"):
        raise ValueError("entry.txt round-trip mismatch")
    text = raw.decode("utf-8").rstrip("\n")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry.txt length fails gate after round-trip")
    print(f"Wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
