import os

LINE = (
    "By 2030 your fridge will order oat milk at 6 a.m., "
    "log your 2 a.m. cheese, and cc your doctor before the door closes."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
