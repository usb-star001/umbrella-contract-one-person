from pathlib import Path

LINE = (
    "My contract covers one person, so when you pulled Priya from "
    "accounting under me, I honoured it exactly and soaked her laptop "
    "bag instead."
)


def check(line: str) -> None:
    # Gate: one sentence, 1-200 characters, not only white space.
    assert 1 <= len(line) <= 200
    assert line.strip() == line and line.endswith(".")
    assert line.count(".") == 1


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
