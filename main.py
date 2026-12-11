"""Write the one-line three-ingredient recipe entry for judging."""

import os

ENTRY = (
    "Potatoes, butter, and garlic: smash boiled potatoes flat, roast in "
    "browned garlic butter until edges shatter — crisp, nutty, "
    "steakhouse-luxurious."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
