# Hot Take — AI Coding Agents

[![Hot Take](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/yappp4/hot-take-v2-yapp/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/yappp4/hot-take-v2-yapp/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)

Entry for the [Hot Take bounty on make.fun](https://make.fun/bounty/u-pucuys-hot-take-adf310bb) — one line, 1 to 199 characters: the most controversial but true take on AI coding agents.

## The line

> AI coding agents let a team ship a feature nobody on the team can explain.

74 characters, one unhedged sentence. It names a concrete habit (shipping a
feature) rather than a vague mood about the technology, and it is the claim
most working engineers would argue about — and lose the argument on, because
large agent-written features really do land in production while nobody on
the team can walk through how they work.

## How it works

`main.py` (pure Python standard library, no network, no third-party
packages) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, mode 0644,
and asserts the 1–199 character gate. It never touches the output
directory itself and never resolves paths from the working directory.

## Why v2 beats v1

v1 (R1 1414/1861, score 429.049) said AI agents "didn't make engineers
faster — they made unreviewed code ship faster and called it
productivity." That is the consensus criticism of AI coding agents: the
safe take everyone already agrees with, with no named practice and a
two-beat setup ("didn't make X — they made Y"). It is also slightly
strawman: teams do still review agent code. v2 drops the setup, names the
concrete habit (shipping a feature), and makes a claim a colleague would
actually argue over — and that holds up, because it happens in real work
every week.

## License

MIT — see [LICENSE](LICENSE).
