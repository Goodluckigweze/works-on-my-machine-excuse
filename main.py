"""One-line excuse entry: writes the line to /output/entry.txt."""

import os

LINE = (
    "Because I was the backend: for 41 days I hand-typed 3,847 JSON replies, "
    "and at 12:04 Priya sat opposite me in the canteen, opened the app, and "
    'got {"status":"ok","lunch":true}.'
)


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} characters, over the 200 cap"
    assert len(LINE.encode("utf-8")) <= 200, "entry is over 200 bytes"
    assert LINE.isascii(), "entry should be pure ASCII"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out_path = "entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters, {len(LINE.encode('utf-8'))} bytes, wrote {out_path})")


if __name__ == "__main__":
    main()
