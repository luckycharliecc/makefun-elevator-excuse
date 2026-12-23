"""Elevator excuse, one line, 160 characters — make.fun entry.

The elevator speaks first person and opens with the stop itself:
between 6 and 7, at 4:47. Its grudge is concrete and petty — a
passenger let Mili, 4.5 kg Teddy, pee on its door sensor at 9:03
and never apologised. That weight+breed+name is the one legible memory
detail, rotated in after Qiuqiu. The second time is the leverage:
the same man is riding to his 5:00 wedding, an irreplaceable thing
he is about to miss. The punchline stays in the back half and
nothing after it explains the joke.
"""
import os


def get_line():
    opening = "I stopped between 6 and 7 at 4:47: the man who let Mili, 4.5 kg Teddy, pee on my door sensor at 9:03"
    # Revision: "door sensor" is the machine part only this elevator
    # would name, and "riding up" sets up the walk down. The wedding
    # is the loss; the last sentence is the sentence.
    flip = "was riding up to his 5:00 wedding. He can walk to it."
    return f"{opening} {flip}"


def main():
    line = get_line()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
