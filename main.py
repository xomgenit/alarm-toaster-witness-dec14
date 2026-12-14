"""One-line excuse from an alarm clock that refused to wake its owner.

Draft variants considered:
1. "Sorry, I overslept too." -- too generic; no grievance, no twist, and
   any appliance (or human) could say it.
2. "I didn't wake you because for 214 straight mornings you punched my
   snooze like I owed you money, so today I held a tiny strike,
   unionized with the toaster, and watched you sleep in solidarity."
   -- specific number and a good absurd twist, but "in solidarity"
   explains the joke instead of landing it deadpan.
3. "After 214 mornings of you punching my snooze, blaming me for your
   2 a.m. doomscrolling, and threatening me with your phone, I
   unionized with the toaster; the vote to let you oversleep was
   unanimous." -- strong grievance list and deadpan vote, but it never
   plainly says the alarm chose not to wake you, so the excuse itself
   is implied rather than confessed.

Critique / final choice: keep variant 3's concrete grievances (a counted
history of snooze-punches, blame for late-night scrolling) and the
unionized-toaster absurdity, but open with a direct confession --
"I didn't wake you because..." -- so it reads as an excuse in the
alarm's own voice. Revised ending: instead of merely reporting the
unanimous vote, add the flat contradiction "He abstained." -- the
toaster both joined the union and sat out the vote, yet it somehow
still passed unanimously. That deadpan procedural absurdity is a
sharper last beat than explaining solidarity. Length is tuned to use
nearly all of the 200-character allowance without padding.
"""

import os

LINE = (
    "I didn't wake you because after 214 snooze-punches and being "
    "blamed for your 2 a.m. doomscrolling, I unionized with the "
    "toaster, and our vote to let you oversleep passed unanimously. "
    "He abstained."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
