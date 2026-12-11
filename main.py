"""Write the winning one-line dog Yelp review to /output/entry.txt.

The line is a Yelp-style review from the dog's point of view, pinned to one
household habit: its owner apologises to the vacuum cleaner, and the dog
keeps score. The gate requires 1-199 characters, so the length is checked
before anything is written.
"""

import os

LINE = "Four stars. She apologises to the vacuum cleaner every time she bumps it. I bark at it daily. It has never once apologised back. Rude."

def main():
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
