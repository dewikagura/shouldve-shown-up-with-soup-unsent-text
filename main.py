# The unsent text: an apology for hiding behind a stock condolence
# line instead of just showing up for a grieving friend.
import os

MESSAGE = (
    "I'm sorry I texted 'let me know if you need anything' the night "
    "your dad died — I knew you'd never ask, and I should've just "
    "shown up with soup and sat on your porch until you felt like talking."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()
