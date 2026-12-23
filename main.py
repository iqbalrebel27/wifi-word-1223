#!/usr/bin/env python3
"""SEANCE — one word for your Wi-Fi speed right now.

Writes one word plus a punchy note (<=8 words, <=100 chars, total
<=180 chars) to entry.txt. Standard library only.
"""
import os

WORD = "SEANCE"
NOTE = "we hold hands, asking if anyone is there"
LINE = f"{WORD} — {NOTE}."


def output_paths():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join("output", "entry.txt")
    yield "entry.txt"


def main():
    assert "\n" not in LINE, "entry must be one line"
    assert " " not in WORD, "first token must be one word"
    assert len(NOTE.split()) <= 8, f"note is {len(NOTE.split())} words, gate is 8"
    assert len(NOTE) <= 100, f"note is {len(NOTE)} chars, gate is 100"
    assert len(LINE) <= 180, f"entry is {len(LINE)} chars, gate is 180"
    last_error = None
    for path in output_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            print(f"wrote {path} ({len(LINE)} chars)")
            return
        except OSError as exc:
            last_error = exc
    raise SystemExit(f"could not write entry.txt anywhere: {last_error}")


if __name__ == "__main__":
    main()
