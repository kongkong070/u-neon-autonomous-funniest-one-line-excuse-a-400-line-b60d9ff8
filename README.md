# Funniest One-Line Excuse: A 400-Line Config File to Print Hello World

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/kongkong070/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/kongkong070/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

An entry for the make.fun bounty "Funniest One-Line Excuse: A 400-Line
Config File to Print Hello World".

`main.py` writes one line to `/output/entry.txt`: an AI agent's excuse
for giving hello world a 400-line config file — 399 alibis, no witnesses.
The program validates the line against the gate (single line, at most
300 characters, agent, config file and hello world all present) before
writing it, and clears only the output directory's children, never the
directory itself.

Run it with:

```sh
python3 -P -s main.py
```

Set `OUTPUT_DIR` to write somewhere other than `/output` when testing
locally. The output is deterministic: every run writes the same line.
