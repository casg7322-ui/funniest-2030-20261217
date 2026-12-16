import os

# One line, 149 characters: escalating 2030 tech (face-scan, PIN,
# tutorial) against the universal hotel-shower gamble.
LINE = (
    "In 2030, Uncle Ray will face-scan, enter a PIN and watch a "
    "4-minute tutorial to start the hotel shower, then emerge "
    "either frozen or lightly poached."
)
assert len(LINE) <= 160 and "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
