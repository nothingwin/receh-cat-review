"""Entry for make.fun 'One Line Only: Your Cat's Honest Review'.

Writes one line to /output/entry.txt: the honest review a cat gives its
human. Star-rated like a real review, scored on the household evidence:
late meals, shut doors, and the one redeeming feature, an ankle under
the duvet that fights back. Gate: UTF-8, 1 to 120 characters.
"""

import os

LINE = (
    "Three stars: meals late, doors shut, but the ankle under the "
    "duvet fights back \u2014 and I respect a worthy opponent."
)
# The contest gate refuses anything outside 1..120 characters.
assert 1 <= len(LINE) <= 120, len(LINE)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
