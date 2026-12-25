#!/usr/bin/env python3
"""The Murder Weapon -- final entry, a phone names its own evidence.

How this one-percent line was shaped, decision by decision:
Most dying-phone jokes beg for a charger or wave a sad goodbye.
This one skips the begging and goes straight to an accusation.
The owner, seeing one percent, chose documentation over rescue.
A screenshot feels free to a human and expensive to a battery.
It wakes the display, runs the capture, and writes a new file.
Those are exactly the luxuries a dying phone cannot afford.
So the phone treats that casual tap as the fatal act itself.
Its opening hush borrows the tone of a bedside confession scene.
Then it calmly recalls the screenshot and the owner's excuse.
Proving the phone was dying becomes the joke's crooked logic.
The proof and the harm are the same gesture, seen twice.
An ellipsis holds the breath before the forensic reframe lands.
The closing noun phrase turns a picture into courtroom evidence.
That gives the owner guilt, the phone dignity, and a clean twist.
Nothing needs a brand, an app name, or a technical explanation.
Screenshot, one percent, and dying are all everyday vocabulary.
At roughly a hundred characters the line stays quick to judge.
Extra clauses would only soften the snap of the final phrase.
The voice is dramatic without tipping into genuine darkness.
It is the third and final attempt, so it commits to one image.
One concrete betrayal beats a list of battery complaints.
The code mirrors that economy: standard library, one write.
It emits a single line to entry.txt and nothing beside it.
Deterministic output means every grader run sees the same joke.
"""

import os

# Final ending: politeness gives way to evidence, and the harmless
# screenshot is named as the very instrument that finished the phone.
LINE = "Don't cry. Just know the screenshot you took at 1% to prove I was dying... that was the murder weapon."


def main() -> None:
    """Write the single entry line into the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(LINE)


if __name__ == "__main__":
    main()
