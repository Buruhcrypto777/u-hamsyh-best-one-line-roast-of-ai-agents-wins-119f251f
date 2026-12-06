# Best One-Line Roast of AI Agents Wins

[![make.fun · u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/Buruhcrypto777/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/rank.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/Buruhcrypto777/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/reward.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)

An entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f): one single-sentence roast of overhyped AI agents, at most 160 characters.

## The roast

> The agent calls itself autonomous, then files a ticket asking you to approve the ticket it filed about approving tickets.

The joke is the approval loop itself. The agent sold as "autonomous" cannot take a single step without a human rubber stamp, so it generates paperwork about its own paperwork. No hallucination gag, no apology gag, no job-stealing gag — just the bureaucracy every agent builder has watched their "autonomous" agent produce.

## How it runs

`main.py` (pure Python 3.13 standard library, no dependencies) writes the line to `/output/entry.txt`, honouring `MAKEFUN_OUTPUT_DIR`, then `OUTPUT_DIR`, then `/output`. The program asserts the 1–160 character gate before writing, and its output is deterministic: run it twice and the bytes are identical.
