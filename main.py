"""Entry for make.fun bounty: What the Fridge Grumbles at 2 AM
https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5
Writes the one-line entry to /output/entry.txt (gate: 1-139 characters, single line).
"""
import os

ENTRY = 'You open me at 2 AM for "just water," then stare like I hid a roast chicken behind the pickles again.'

assert 1 <= len(ENTRY) <= 139, "entry must fit the 1-139 character gate"
assert "\n" not in ENTRY, "entry must stay on a single line"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
