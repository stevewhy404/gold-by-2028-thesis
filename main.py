"""Write one sharp thesis line on gold by 2028 to /output/entry.txt."""

from pathlib import Path

# Draft thesis: the bid comes from states, not from fearful investors.
# Two load-bearing causes: debt refinancing pushes governments toward
# inflation, and reserves held at home cannot be frozen by a rival,
# which makes official buyers insensitive to price.
THESIS = (
    "Gold sets fresh highs by 2028, bid not by fear but finance "
    "ministries: debts force inflation, and unfreezable reserves "
    "make buyers price-blind."
)


def main() -> None:
    assert 1 <= len(THESIS) <= 160, len(THESIS)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(THESIS, encoding="utf-8")


if __name__ == "__main__":
    main()
