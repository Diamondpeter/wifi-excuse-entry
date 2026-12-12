# wifi-excuse-entry
#
# Entry for make.fun's "The Funniest One-Line Excuse Your Wi-Fi Gave
# for Dropping" bounty: one line, at most 200 characters, in the
# router's own voice, written to /output/entry.txt.

import os

# Draft pool kept for the record; the shipped line is chosen below.
CANDIDATES = [
    "I didn't drop; I saw 38 devices, the microwave warming up, and "
    "your 3 a.m. 'quick update', so my green light filed for annual leave.",
    "I didn't drop you; I blinked once and your 47 tabs, two TVs and "
    "a fridge all screamed 'he's gone' like I'd emigrated.",
    "Sorry, I wasn't down - I was hiding behind the sofa from the 19 "
    "devices that call me 'the fast one' and never say thank you.",
]


def excuse():
    # Final pick: the strike angle beat the microwave/hiding drafts -
    # concrete router detail (one blinking light, device count, the
    # undusted box, its dead predecessor) with a quotable twist.
    return (
        "I'm not down, I'm on strike: one blinking light, 43 devices, "
        "a fridge with opinions, and nobody has dusted me since the "
        "router before me died."
    )


def main():
    line = excuse()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
