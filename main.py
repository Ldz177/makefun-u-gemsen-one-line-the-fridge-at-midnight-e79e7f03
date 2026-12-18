"""One Line: The Fridge at Midnight.

Chosen from 28 candidates written across distinct angles (roommate labels,
interrogation light, leftover archaeology, calorie accounting, cat witness,
tomorrow-me sabotage, sad-snack assembly, and more), then run through a
pairwise elimination bracket judged on exact-scene fit, end twist, specific
detail, word economy, and freshness. The winner beat the runner-up
(14 grapes, two meatballs, and a cheese slice folded into a sad taco)
because its labelled-food identity twist is rarer among thousands of
entrants and lands on the final word. Three micro-variants of the champion
were compared; "so slowly ... by the last bite" was kept because it gives
the absurd legal transformation a mechanism. See dev/candidates.md.
"""

import os

LINE = (
    'I opened the fridge at midnight for water, found my roommate\'s '
    'tiramisu labeled "DO NOT TOUCH, GREG," and ate it so slowly that '
    "by the last bite I had legally become Greg."
)


def main() -> None:
    assert len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
