"""Entry for make.fun "The Office One-Liner Open".

Writes one office joke to /output/entry.txt. The line turns on office
bureaucracy outliving its object: the plant gets a watering rota, a
backup rota, and a Slack channel, then dies in March while the updates
keep coming. Deadpan, specific, and built to sound overheard.
"""

import os

ENTRY = (
    "The office plant has a watering rota, a backup rota, and a Slack "
    "channel. It died in March. We still post updates."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    # The pick is one line of 114 characters: pin that exact shape so a stray
    # edit cannot silently change the entry the jury reads.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry outside 1-280 gate"
    assert len(ENTRY) == 114, "entry must stay the verified 114-character line"
    assert "\n" not in ENTRY, "one-liner must stay on a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
