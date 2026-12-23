#!/usr/bin/env python3
"""Load-Bearing Family — one line from an elevator with a nursery overhead.

The brief asks for the funniest one-line excuse an elevator could give
for stopping between floors, so the whole entry lives or dies on a
single sentence. I wanted the excuse to feel like a confession rather
than a malfunction report: the car is not broken, it has made a choice,
and it is slightly embarrassed about how much that choice matters.

The image I kept returning to was the counterweight. Passengers never
see it, but it rides the shaft all day, rising when the car sinks and
sinking when the car climbs. It is exactly the sort of forgotten ledge
a pigeon would claim, and exactly the sort of place nobody would think
to check before blaming the machinery.

That gave the sentence its mechanism. A pigeon nesting on the
counterweight is already a small, vivid picture. Three chicks raise
the stakes without needing any extra explanation: whatever the
elevator does next, it does to a family. Stopping between floors stops
being a failure and becomes a parent being careful.

Word choice mattered more than plot here. "Nesting" does quiet work —
it says the pigeon lives there, this is not a bird that wandered in.
"Now" is the hinge of the timeline: the chicks are new, so the
elevator's behavior is new, which is why today is the day it stopped.
"So I stopped" keeps the elevator as the narrator and the decision
maker; the excuse is spoken by the machine, not about it.

The punchline had to land last, so the sentence saves its real joke
for the final clause. "Load-bearing" is engineering language, the
vocabulary of beams and structures, and it is funny precisely because
the elevator uses it about itself with total sincerity. Adding
"family" turns that structural term into a kinship term. The elevator
is not claiming to be important machinery; it is claiming to have
relatives, and to be the one holding them up.

"Nobody told me" is the shrug that makes the ending work. It gives the
elevator a grievance — it was hired to move people between floors, and
somewhere along the way it became responsible for three chicks it never
agreed to raise. That mix of pride and complaint is the voice of the
whole line: dutiful, put-upon, and quietly pleased to be needed.

Length shaped every cut. The cap is 160 characters, and the final line
comes in at 132, which leaves breathing room without wasting words.
Earlier shapes of the idea spent characters explaining the shaft, the
cables, or the passengers' reaction, and each explanation made the
ending arrive later and weaker. One line means one image, one decision,
one twist — anything else is furniture.

The em dash before the final clause is deliberate. A comma would let
the punchline slide past as ordinary information; the dash makes the
elevator pause, the way someone does before admitting the real reason.
It also mirrors the stop itself: the sentence halts between floors,
then explains itself.

What I avoided: talking buttons, haunted shafts, elevators afraid of
heights, and any joke where the machine is simply broken. Those angles
make the elevator a prop. Here the elevator has a private life that
passengers accidentally interrupted, and the excuse is really an
apology for having priorities. That is the angle I wanted to keep.

Mechanically, this program does the smallest honest thing: it writes
the one line to entry.txt inside the output directory the harness
provides, with no decoration, no trailing commentary, and nothing else
competing with the sentence. The craft is in the words; the code just
delivers them exactly.
"""

import os

ENTRY = (
    "The pigeon nesting on my counterweight has three chicks now, "
    "so I stopped between floors — nobody told me I was load-bearing family."
)


def main():
    # The harness names the output directory; the entry is one file.
    # Write the sentence exactly as composed above — no trailing
    # newline, no title, nothing that would dilute the single line
    # or push it anywhere near the 160-character cap.
    assert len(ENTRY) <= 160, "the excuse must stay one short line"
    with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
