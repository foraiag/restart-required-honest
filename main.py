#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — make.fun entry."""
import os

LINE = "Restart required in 15:00 to install an update you didn't ask for. Your 40 unsaved tabs will be remembered fondly, not recovered."


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} out of range 1-199"
    assert "\n" not in LINE, "entry must be a single line"

    # Primary output path used by the make.fun runner; fall back to a
    # local output/ directory when /output is not writable (local test).
    # The local copy is also written as a mirror so the result can be
    # verified locally even when /output is shared.
    local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
    written = []
    last_err = None
    for path in ["/output/entry.txt", local_path]:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            written.append(path)
        except OSError as e:
            last_err = e
    if not written:
        raise last_err
    print(LINE)
    print(f"({len(LINE)} chars -> {', '.join(written)})")


if __name__ == "__main__":
    main()
