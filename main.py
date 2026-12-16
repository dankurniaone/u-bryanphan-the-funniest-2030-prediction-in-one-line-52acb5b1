import os


LINE = (
    "In 2030, our front door will scan Biscuit the dog in at 6:42 p.m., "
    "then ask me for the password while I stand in a hat, "
    "arms full of groceries."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
