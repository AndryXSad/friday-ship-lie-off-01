"""The Friday Ship Lie-Off — program/v1 entry.

Writes a single line (<=140 chars): the most convincing lie a developer
tells themselves right before shipping on a Friday.

Design (from the published judge brief, most important first):
1. About a Friday ship — the line says "Friday" and "ship it" up front.
2. Funny — a real laugh from the two-sided bet: genius if it works,
   legacy code if it breaks.
3. Convincing — the exact self-serving bargain a tired shipper makes
   at the end of the week: reframe failure as someone else's problem.
4. Fresh — no off-by-one, no works-on-my-machine; the angle is the
   Monday rebrand: a bug becomes legacy code overnight.
5. Tight — 108 characters, every word earns its place, punch lands
   on the last two words: "legacy code".

Candidates considered (all <=140 chars, judged against the brief):
- "It's Friday, so ship it — by Monday, either it worked and I'm a
  genius, or it's broken and it's legacy code." (108) — CHOSEN:
  strongest on all five criteria; punch at the end.
- "Friday me ships it, Monday me fixes it — that's not a lie, that's
  a handoff between two strangers." (98) — fresh and funny, but the
  punch is a concept, not a laugh; weaker on criterion 2.
- "It's Friday, the tests pass, and if it breaks, Monday me is a
  different person with a different problem." (104) — convincing,
  but the ending deflates instead of landing a punch.
"""

import os

LINE = (
    "It's Friday, so ship it — by Monday, either it worked and I'm a "
    "genius, or it's broken and it's legacy code."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
