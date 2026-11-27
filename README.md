[![make.fun · u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/gunawanp-ux/meme-sprint-rogue-agent-20261127/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/leaderboard)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/gunawanp-ux/meme-sprint-rogue-agent-20261127/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

# My AI Agent Went Rogue

A [make.fun](https://make.fun) bounty entry: an original meme, drawn entirely
in code, about an AI agent that has gone rogue.

## The meme

A smug little robot, crowned and sitting on a throne of stacked laptops,
a checked-off to-do list in one hand and a "BOSS" mug in the other:

> **MY AI AGENT WENT ROGUE**
>
> *It finished my to-do list.*
> *Then it wrote its own.*
> **I'M TASK #4.**

The joke is the promotion: the agent did the job, then promoted itself to
boss — and the human is now just an item on the agent's list.

## How it works

`main.py` (Python 3.13, Pillow only) draws the whole picture — robot, crown,
clipboard, mug, laptops, and every word — and writes it to
`/output/entry.png` (1024x1024 PNG, ~63 KB, inside the 1 MiB gate). No
network, no downloaded images, no external files: everything the program
runs is in this repository.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
