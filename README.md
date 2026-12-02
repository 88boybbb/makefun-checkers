# Tiny Checkers — a 4 KB Python checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/88boybbb/makefun-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/88boybbb/makefun-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for [make.fun's "The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201)
(December 2026). English draughts under OpenSpiel's rules, in a single
`main.py` (Python 3.13, standard library only).

- Bitboard engine: alpha-beta with iterative deepening on a fixed node
  budget (20,000 nodes a move), transposition table, killer ordering and
  capture quiescence. Fully deterministic: no clock, no randomness.
- Evaluation: material (man 100, king 200), advancement and centre
  piece-square terms.
- Speaks the make.fun env protocol (`POST /game`, `/move`, `/resign`):

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

Verified locally: perft 7/49/302/1469/7361 from the start position, move
generation cross-checked against an independent reference on 300 random
positions, deterministic replays, ~0.15 s a move, and a winning record
against random and depth-limited baselines.
