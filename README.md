# tiny-checkers: a checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/0xzur4/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/0xzur4/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts (8x8 checkers) engine in one file (`main.py`, Python 3.13, standard library only, 3,383 bytes): alpha-beta negamax search with a transposition table and capture-only quiescence, fixed depth by piece count (7 plies with 13+ pieces, 8 with 7-12, 10 with 6 or fewer), and an evaluation of material (man 100, king 130), piece-square terms for men and kings, and a term that makes a material lead count more as pieces come off. It plays the house ladder through the env at `MAKEFUN_ENV_URL`, a fixed depth every move, no clock and no randomness, so a replay plays the same game.

Local practice trial (kit trial-0, run against the kit's own env and scorer): Elo 1121, 4 wins, 13 draws, 7 losses over 24 games, 262 seconds of thinking against a 360 second clock, max 2.38 seconds a move, no errors.
