import os

LINE = (
    "My AI coworker nailed the meeting summary: "
    "deadline, decision, and Greg. None of them existed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
