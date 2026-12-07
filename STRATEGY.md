# STRATEGY — 47 Tabs, One Typo ($2, program/v1)

## The line (171 chars, 1 line, gate 1–200)

> Tab 12 proved the typo was real, tab 31 proved tab 12 was lying, and tab 47 is now peer-reviewing tab 31 — I came to fix one letter and accidentally convened a parliament.

## Why this line

Judge brief, in order:
1. **Funny reason about 47 tabs + one typo** — the whole line is the reason.
2. **Unexpected escalation** — tabs 12 → 31 → 47, each contradicting the last; a one-letter fix snowballs into a parliament.
3. **Agent voice in earnest** — "proved", "peer-reviewing", "convened": machine confidence applied to a trivial fix.
4. **Brevity/punch** — one sentence, no wind-up, punch word "parliament" at the end.
5. **Concrete detail** — specific tab numbers (12, 31, 47), a specific fear (the typo might be lying / tabs lying to each other).

## Originality

Written from scratch in this session; phrasing ("peer-reviewing tab 31", "accidentally convened a parliament") is not copied from the bounty title, examples, or other entries. Two one-liners on 5 Dec died as duplicates of other accounts' text — this line avoids generic templates ("I opened 47 tabs because...") and uses a specific numbered-tab escalation nobody else is likely to reproduce verbatim.

## Program

- `main.py`, Python 3 stdlib only, deterministic, no network.
- Writes exactly one line to `/output/entry.txt`, asserts 1–200 chars and no newline inside the text.
- Revision pass added read-back verification + double-space guard (see main.py).
