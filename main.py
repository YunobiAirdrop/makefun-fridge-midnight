import os

LINE = (
    "At 12:23am I opened the fridge, scooped 40 grams from the exact center "
    "of Priya's labeled tiramisu, smoothed the crater with a hot spoon and "
    "re-dusted the cocoa, then my phone buzzed: her 11:58pm photo, crater "
    "circled in red — for evidence."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
