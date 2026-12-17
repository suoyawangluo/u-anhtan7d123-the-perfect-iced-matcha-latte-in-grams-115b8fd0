import os

ENTRY = """Perfect Iced Matcha Latte
4g ceremonial matcha
40g water, 75C
10g honey or syrup
150g cold milk
120g ice

1. Sift matcha into a bowl, add 75C water, whisk in a fast W motion 20 seconds until smooth, foamy, clump-free.
2. Stir sweetener into the warm matcha to dissolve.
3. Ice in a glass, pour in milk, then pour matcha slowly over a spoon's back so it layers green on white. Stir to drink.

Tip: 75C, never boiling, or matcha turns bitter; 4g to 150g milk stays vivid, not milky.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
