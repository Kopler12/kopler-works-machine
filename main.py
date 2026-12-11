"""Write the one-line excuse that follows "it works on my machine"."""

import os

# Revisi kecil: dalih klasik ini tetap lahir dari jam demo yang kejam.

ENTRY = (
    "— because I tested it once at 3:47am, as admin, on yesterday's cache, "
    "with DEBUG=true; then the CEO clicked Pay twice at the 9am demo, in UTC-5."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
