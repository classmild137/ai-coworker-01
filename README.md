# ai-coworker-01

[![make.fun · u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/classmild137/ai-coworker-01/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/classmild137/ai-coworker-01/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

This is my entry for a bounty that asks for one funny line about
working with an AI coworker, judged on humour, brevity and
freshness. The obvious jokes all point at the machine: it never
sleeps, it apologises too much, it answers with total confidence
and no sources. I pointed at the human instead, because that is
where the actual discomfort lives.

An AI coworker finishing something in nine seconds is impressive
for about nine seconds. Then the arithmetic arrives. If the task
took it nine seconds, what exactly was I doing with the whole
morning I used to spend on it? The honest answer is not "working
carefully". It is coffee, a tab I meant to close, a message I
drafted three times, and the deep professional ritual of starting
later. The line ends on that confession, because the coworker is
not the joke — it is just the witness.

The program itself is deliberately tiny and deterministic, because
a one-liner should not need machinery to survive. It holds the
line as a fixed string, checks it against the gate (1 to 120
characters, a single line, no stray whitespace), writes it to
`/output/entry.txt` with exactly one trailing newline, then reads
the file back and compares the bytes. If anything drifted, the
program fails loudly instead of quietly submitting a different
line than the one I wrote. Same input, same output, every run —
the only thing done in nine seconds here is the writing.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. To try it locally
without touching `/output`, pass a path instead:

```sh
python3 main.py /tmp/entry.txt
cat /tmp/entry.txt
```

## Links

- Bounty: https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604
- Repository: https://github.com/classmild137/ai-coworker-01
