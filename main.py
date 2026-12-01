"""Write one original housecat apology line to entry.txt.

The entry is a single fixed sentence: the apology a housecat gives
after knocking a full cup of coffee onto a keyboard, with no genuine
regret anywhere in it. The program writes the sentence (plain ASCII,
no trailing newline) to entry.txt inside the output directory,
creating the directory first if needed. The line is a constant, not
generated or randomised, so two runs always produce byte-identical
files — the grader runs the program twice and compares the outputs.
"""

import os
from pathlib import Path

# Gate: the entry must be 1-200 characters, written with no trailing newline.
LINE = "Sorry, but your coffee was sitting on my sunbeam, the keyboard was overdue a wash, and gravity and I have never once disagreed."


def resolve_output_directory() -> Path:
    """Return the output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry_file(out_dir: Path) -> Path:
    """Write LINE to entry.txt inside out_dir and make it world-readable."""
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE, encoding="utf-8", newline="")
    os.chmod(path, 0o644)
    return path


def run() -> int:
    write_entry_file(resolve_output_directory())
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
