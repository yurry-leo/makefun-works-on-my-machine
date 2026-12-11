#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Entry for make.fun bounty
https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016

The program writes exactly one line -- the excuse that comes right after
"it works on my machine" -- to /output/entry.txt, which is what the
make.fun program/v1 harness reads and gates (UTF-8, 1-200 characters,
not only whitespace).

Candidates considered (the crowded angles -- undocumented env var,
DEMO_MODE flag, timezone, warm cache -- were already all over the
entry titles, so they were dropped):
  * the fix lives in an unstaged file called auth_REAL_final.py, and
    the commit shipped at 2:47 a.m. without it;
  * localhost:3000 was still Tuesday's build, today's code died on
    the taken port, and the ghost got demoed to the CTO at 9:04;
  * the dev server has not restarted since March, so it runs code
    that exists in no commit (chosen: the exact thing that differed,
    an exact hour, and an exact person -- on-call -- who met the
    version that actually shipped).
"""

import os

LINE = (
    "It works on my machine because my dev server hasn't restarted "
    "since March \u2014 it runs code that exists in no commit, and at "
    "3:12 a.m. on-call met the version I actually shipped."
)

# Write-guard, mirroring the gate: one line, 1-200 characters,
# not only whitespace. Fail loudly here rather than ship an
# invalid entry.txt.
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, limit is 200"
assert LINE.strip(), "line must not be only whitespace"


def main() -> None:
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
