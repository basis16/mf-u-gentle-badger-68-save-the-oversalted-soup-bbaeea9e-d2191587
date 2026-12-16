#!/usr/bin/env python3
"""Write a rescue plan for an oversalted vegetable soup.

Dependency-free and deterministic: no network, no randomness, no input.
The output directory defaults to /output and can be overridden with the
MAKEFUN_OUTPUT_DIR environment variable (used for local testing).
"""

import os
from pathlib import Path

ENTRY = """\
1. Ladle out one-third of the broth; freeze it labelled "salty stock" for unsalted rice. Top up with 500 ml hot water, back to a simmer (2 minutes).
2. Add 2 peeled potatoes in 2 cm cubes and 1 grated carrot; simmer 12 minutes until tender, leaving them in as unsalted bulk.
3. Stir in 2 tsp lemon juice or vinegar and 1/2 tsp sugar; taste, and repeat once if still harsh.
4. Rest 2 minutes, then serve over plain rice or with unsalted bread, plus a spoon of yogurt if you have it.
Why it works: dilution and unsalted bulk lower the salt in every spoonful; acid and sugar soften how sharp it tastes.\
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
