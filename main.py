"""Write one funny, realistic prediction for 2030 to /output/entry.txt."""

import os

LINE = (
    "2030: Grandma's self-driving car drops her at bingo, parks itself, "
    "and texts the family chat: 'She won again. She's buying the next round.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
