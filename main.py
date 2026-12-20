"""What the Fridge Grumbles at 2 AM — one-line complaint entry.

Writes the chosen line to /output/entry.txt (UTF-8, 1-139 characters).
The fridge kept the bottle cold for seven years, counted the lie,
and kept the one piece of evidence only it could hear.
"""

import os

ENTRY = (
    "I kept Ruth's wedding champagne cold 7 years. "
    "At 2 a.m. Colin drank it from the bottle, told her it went flat. "
    "Ruth, I heard the pop."
)


def validate(entry: str) -> str:
    """Guard the gate: one line, UTF-8 text, 1-139 characters, not blank."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 139:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-139")
    entry.encode("utf-8")  # raises if not encodable
    return entry


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
