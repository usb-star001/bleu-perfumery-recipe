"""Write the 30.0g inspired-by perfume recipe to /output/entry.txt."""

import os

RECIPE = """Original inspired-by blend from public notes, not the proprietary formula. 30.0g spray, 15.0% load.
Perfumer's alcohol 25.5g (85.0%). Lemon 0.9g (3.0%, bright top), mint 0.45g (1.5%, cool top), grapefruit 0.9g (3.0%, bitter heart), ginger 0.45g (1.5%, warm spicy heart), cedarwood 0.9g (3.0%, dry base), sandalwood 0.6g (2.0%, creamy base), incense 0.3g (1.0%, resinous base). Fragrance oils 4.5g; total 30.0g, 100%.
1. Weigh oils into a glass vial. 2. Add alcohol, cap, shake 30 seconds. 3. Macerate 14 days in a cool dark cupboard, shake daily. 4. Chill 24 hours in fridge. 5. Filter through a coffee filter into a spray bottle. 6. Rest 48 hours before use; store cool and dark.
Patch test: dab a drop on inner elbow, wait 24 hours; stop if redness or itching appears. Keep from eyes and flames."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
