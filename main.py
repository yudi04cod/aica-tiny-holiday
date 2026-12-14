#!/usr/bin/env python3
"""Aica Tiny Holiday — make.fun entry.

Writes one deterministic line (max 140 characters) to
/output/entry.txt, falling back to ./output/entry.txt.
"""
import os
import sys
# Stdlib only; output validated before writing.

# Deterministic by design: no randomness, no network, no clock reads.

LINE = "International Leftover Day: eat yesterday's food standing in front of the open fridge like it just premiered."
MAX_CHARS = 140


def validate(text):
    if not text or text != text.strip():
        raise ValueError("empty or padded text")
    if len(text) > MAX_CHARS:
        raise ValueError("text exceeds %d characters" % MAX_CHARS)
    for ch in text:
        if ch in "\n\r" or ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("control character in text")
    text.encode("utf-8").decode("utf-8")
    return text


def output_path():
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return os.path.join(base, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    payload = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload + "\n")
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
