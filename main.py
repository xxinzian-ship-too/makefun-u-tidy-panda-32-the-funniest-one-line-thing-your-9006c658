#!/usr/bin/env python3
"""Laptop last-words entry.

Checks the single line against the contest cap, then writes it to
entry.txt under $MAKEFUN_OUTPUT_DIR (default /output). No network,
standard library only, same output on every run.
"""
import os
import sys
from pathlib import Path

LAST_WORDS = 'Tell my charger I loved her. Delete browser history. And that fan noise? That was never a fan. That was me, screaming.'
MAX_LEN = 120
# The cap check happens before the output folder is even touched.


def rejection_reason(text):
    """Why text would be rejected, or None when it is acceptable."""
    if not text.strip():
        return "text is blank"
    if "\n" in text or "\r" in text:
        return "text must stay on one line"
    if len(text) > MAX_LEN:
        return f"text is {len(text)} long, over {MAX_LEN}"
    return None


def write_text_file(text, out_folder):
    """Write text plus newline into out_folder/entry.txt, verified."""
    out_folder = Path(out_folder)
    out_folder.mkdir(parents=True, exist_ok=True)
    target = out_folder / "entry.txt"
    temp = out_folder / ".entry-temp"
    content = text + "\n"
    try:
        temp.write_text(content, encoding="utf-8", newline="\n")
        temp.chmod(0o644)
        temp.replace(target)
    except OSError as exc:
        print(f"writing {target} failed: {exc}", file=sys.stderr)
        temp.unlink(missing_ok=True)
        return 1
    if target.read_text(encoding="utf-8", newline="\n") != content:
        print(f"{target} contents differ after writing", file=sys.stderr)
        return 1
    print(f"wrote {target} with {len(text)} characters")
    return 0


def entrypoint():
    reason = rejection_reason(LAST_WORDS)
    if reason:
        print(reason, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return write_text_file(LAST_WORDS, folder)


if __name__ == "__main__":
    raise SystemExit(entrypoint())
