import os

LINE = (
    "Snooze five logged. I'm telling your 9 a.m. meeting the blanket "
    "won, the floor was cold, and last night's 'new me' has resigned."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
