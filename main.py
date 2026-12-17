"""Late to work excuse entry."""

import os

LINE = "Sorry I am late: my GPS insisted on the scenic route, and by scenic it meant three counties."


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip() or len(text) > 280:
        raise ValueError("entry must be non-empty and at most 280 characters")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
