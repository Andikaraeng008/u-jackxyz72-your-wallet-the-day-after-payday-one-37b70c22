# Wallet Day After Payday, Pilihan 3: one line, at most 200 characters.
from pathlib import Path

LINE = (
    "You promised to save this month. Then came the Steam sale, "
    "your friend's loan, and iced coffee for six coworkers. "
    "I'm a wallet-shaped apology."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
