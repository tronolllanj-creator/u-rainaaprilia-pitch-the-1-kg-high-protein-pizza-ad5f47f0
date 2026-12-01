"""1 kg high-protein pizza pitch entry for make.fun."""
# Pinned pitch: the judge scores this exact text; write it verbatim.

import os

PITCH = (
    "Meet the ultimate 1 kg high-protein pizza that delivers 145g of protein "
    "without tasting like health food. We build a golden, crispy crust from "
    "250g high-protein flour, 200g Greek yogurt, and 50g egg whites. It gets "
    "smeared with 100g of garlicky plum tomato sauce, then piled high with 250g "
    "of juicy seasoned chicken breast and 150g of low-fat melted mozzarella. "
    "Baked hot at 230°C in any standard home oven, this massive pie turns out "
    "blistered, cheesy, and deeply satisfying. You get the crunch of a pizzeria "
    "crust and the gooey drip of real cheese, packing a full kilo of pure "
    "comfort food."
)


def main():
    content = PITCH
    char_count = len(content)

    if not (1 <= char_count <= 600) or content.isspace():
        raise ValueError("Content validation failed: must be 1-600 non-whitespace characters.")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content + "\n")

    print(f"Output path: {output_path}")
    print(f"Character count: {char_count}")


if __name__ == "__main__":
    main()
