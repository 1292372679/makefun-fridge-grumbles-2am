"""Entry for make.fun bounty: What the Fridge Grumbles at 2 AM.

The bounty asks for the single funniest one-line complaint from a
refrigerator at 2 AM. The gate accepts UTF-8 text of 1 to 139
characters on a single line in /output/entry.txt.

Bounty page:
https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5
"""

import os

ENTRY = (
    'You open me at 2 AM for "just water," then stare like '
    "I hid a roast chicken behind the pickles again."
)


def check_entry(text: str) -> str:
    """Return the entry after checking it against the gate rules."""
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= 139:
        raise ValueError("entry must be 1-139 characters long")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on a single line")
    if not cleaned:
        raise ValueError("entry must not be only white space")
    return cleaned


def output_path() -> str:
    """Pick the sandbox output directory, or a local one for testing."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main() -> None:
    entry = check_entry(ENTRY)
    assert len(entry) == 101
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
