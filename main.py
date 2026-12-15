"""The Fridge Texts at 3AM — one line, written to /output/entry.txt."""

from pathlib import Path

LINE = "3am. fourth visit. i'm a fridge, not a streaming service — nothing new dropped, it's still cheese."


def checked(line: str) -> str:
    """The gate takes 1 to 160 UTF-8 characters, not only white space."""
    if not 1 <= len(line) <= 160 or not line.strip():
        raise ValueError("entry line outside the 1-160 character gate")
    return line


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(checked(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
