"""Adulthood, Reviewed in One Sentence -- make.fun entry.

A one-sentence review of adulthood: finally buying all the snacks you
wanted as a kid, then being too tired to eat them.

Freedom, priced in snacks and sleep.

The line: "Adulthood is finally buying all the snacks you wanted as a kid,
then being too tired to eat them."
"""

import os

# The review itself: the freedom arrives, the energy does not.
LINE = "Adulthood is finally buying all the snacks you wanted as a kid, then being too tired to eat them."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
