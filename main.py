"""Your wallet the day after payday: one honest line, stdlib only."""
import os

LINE = "Yesterday I was a salary with ambitions; today I guard three loyalty cards and a receipt for a $48 candle called 'Financial Stability.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
