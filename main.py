"""Entry for make.fun "The Office One-Liner Open" (R2, round 4 pick).

Writes one office joke to /output/entry.txt. The R1 plant line finished
#152/2,148. Four maximization rounds followed: the parking line (C7b)
beat the plant in both juries but its office anchor stayed peripheral
(K1=4) and every attempt to close that minus cost more than it paid.
Round 4 built hybrids from fresh external structures (a boss playing
back an impersonation voice note at the all-staff meeting; a hiding
escalation chain where each boss hides from their own boss). A four-judge
panel plus a micro round picked the stairwell line: a pure office
hierarchy (employee -> manager -> director), a human carrying the
shame, a time anchor, and a two-word deadpan closer.
"""

import os

ENTRY = (
    "I hide in the stairwell at 2 from my manager; he hides there too, "
    "from the director. We nod."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    # The pick is one line of 92 characters: pin that exact shape so a stray
    # edit cannot silently change the entry the jury reads.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry outside 1-280 gate"
    assert len(ENTRY) == 92, "entry must stay the verified 92-character line"
    assert "\n" not in ENTRY, "one-liner must stay on a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
