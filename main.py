"""Write the one-line excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "It works on my machine because my machine is the only witness "
    "I could bribe with RAM, and the README is its sworn statement."
)


def main() -> None:
    output = Path("/output/entry.txt")
    assert 1 <= len(LINE) <= 280
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
