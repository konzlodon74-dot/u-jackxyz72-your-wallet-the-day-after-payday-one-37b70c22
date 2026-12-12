import os

LINE = (
    "Yesterday I held $2,180 and your rent-and-savings speech. "
    "Today I hold $6.23, a $214 DoorDash 'grocery' receipt, "
    "$89 in Target candles, and another IOU you swore was the last one."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
