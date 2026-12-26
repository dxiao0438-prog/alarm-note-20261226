import os

LINE = (
    "To whom it may concern: I rang at 7:00, got snooze-slapped nine "
    "times, and entered witness protection. Do not look for me. "
    "He'll be in at ten. — His alarm clock"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
