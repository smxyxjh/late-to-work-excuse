"""Write the funniest late-to-work excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry I am late: my GPS insisted on the scenic route, "
    "and by scenic it meant three counties."
)


def main() -> None:
    if "\n" in LINE:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"excuse length out of range: {len(LINE)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
