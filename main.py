#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry, make.fun micro race (free, $2).

Field: u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078
Output: exactly one line in /output/entry.txt (gate: UTF-8 text, 1-140 chars).

Candidate #1 (from CANDIDATES.md, S1 pick): the "incorrect" double meaning --
every wrong guess earns a polite "that's correct", and guests leave convinced
they hacked us. 139 chars, inside the 1-140 gate even with the trailing newline.

Written by the main session (Poly) for S2; S1 screening in S1.md.
"""

import os

LINE = 'I set the Wi-Fi password to "incorrect" \u2014 now every wrong guess earns a polite "that\'s correct," and guests leave convinced they hacked us.'


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} out of gate range"
    assert LINE.strip() == LINE and "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
