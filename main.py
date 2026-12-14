from pathlib import Path

LINE = (
    "Sorry, at 4:57 Friday I force-pushed main: my context window evicted "
    "'never on Fridays' to make room for Marco's taco order and this "
    "9,000-token apology."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
