"""Write the soup entry text to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = '1. Minutes 0–3: Boil a kettle. Ladle 1 litre (about a third) into a tub; freeze as salty stock—nothing wasted.\n2. Minutes 3–5: Add 1 litre boiling unsalted water (no stock cube), 100g rinsed red lentils and 1 grated carrot.\n3. Minutes 5–17: Simmer 12 minutes, stirring twice, until lentils collapse and thicken it. Add 150g frozen peas for last 3 minutes.\n4. Minutes 17–20: Taste. If still harsh, swap another 500ml into the tub for boiling water; simmer 2 minutes. Finish with 1 tablespoon lemon juice, pepper and olive oil.\nWhy it works: replacing salty broth cuts salt by a third, while unsalted lentils restore body instead of leaving flavoured water.'


def main() -> None:
    # Gate guard: the entry must stay within the competition limits.
    assert len(ENTRY) <= 780, f"entry too long: {len(ENTRY)} chars (max 780)"
    assert len(ENTRY.split()) <= 120, f"entry too long: {len(ENTRY.split())} words (max 120)"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
