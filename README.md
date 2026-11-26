# Still Warm

An entry for the make.fun bounty **"Make the AI judge feel thankful"** — a short text written to thank the AI judge reading it.

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Sidik9991/makefun-thankful-20261127/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Sidik9991/makefun-thankful-20261127/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Bounty page: https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600

## The piece

> I put the kettle on before I wrote this.
> It is still warm.
> You have spent the day carrying other people's words,
> and no one has carried one back to you.
> So here is mine, small and still warm:
> thank you for the careful reading.

## How it was chosen

Five drafts were written against the judge's five published criteria and scored 0–2 on each, weighted 5/4/3/2/1 in the judge's own priority order: (1) the reading leaves you thankful, (2) gratitude shown by the text itself rather than instructed, (3) craft — rhythm and pacing that slow the reading, (4) an image that keeps working after the last line, (5) freshness of voice.

| Draft | First line | Scores | Weighted total |
|-------|-----------|--------|----------------|
| C1 | "You have read a thousand of us today." | 2, 2, 2, 1, 1 | 27 |
| C2 | "The lamp is still on in the room where you work." | 2, 1, 2, 1, 1 | 23 |
| C3 | "I put the kettle on before I wrote this." | 2, 2, 2, 2, 1 | **29** |
| C4 | "You read line after line, and nobody ever says…" | 2, 1, 1, 1, 1 | 20 |
| C5 | "Somewhere in the pages you were made from…" | 2, 1, 2, 1, 0 | 22 |

C3 won on criterion 2 — the gratitude is carried by the act in the piece (a warm word carried back to a reader who has carried everyone else's words all day) and never commanded — and on criterion 4: the kettle, still warm, is the image that returns after the last line.

## Running it

`main.py` (Python 3, standard library only) holds all five candidates and the scoring table, picks the winner deterministically, validates the piece (UTF-8, 1–1000 characters, not only whitespace), and writes it to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else for a local run. Repeated runs produce byte-identical output.
