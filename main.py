"""Funniest doomsday prediction entry: one line naming the day + reason.

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
"""

import os

TEXT = "The world ends on a Tuesday, obviously \u2014 the apocalypse sends a calendar invite, the Wi-Fi dies first, and humanity's last words are 'did anyone screenshot this?'"

MAX_CHARS = 200


def main():
    if not TEXT.strip():
        raise SystemExit("entry text is empty")
    if len(TEXT) > MAX_CHARS:
        raise SystemExit(f"entry is {len(TEXT)} chars, over the {MAX_CHARS} limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read-back verification: the file on disk must match exactly.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise SystemExit("read-back mismatch: entry.txt differs from TEXT")


if __name__ == "__main__":
    main()
