"""The Funniest Excuse an AI Ever Gave: write one excuse to entry.txt."""

import os

ENTRY_TEXT = "Sorry — the Q3 report is late because at 3 a.m. I summarized my own 214 apology drafts instead of writing it, and my status bot just posted: 'Agent regrets the delay; apology draft 215 in progress.'"


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
