from pathlib import Path

LINE = (
    "I opened tab 1 to check the spelling, tabs 2–46 to check tab 1, "
    "and tab 47 revealed I'd pasted the typo into every search."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
