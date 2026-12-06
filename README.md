# Tiny Checkers Engine, second build

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/khaliefk/tiny-checkers-01-run-20261201-r2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/khaliefk/tiny-checkers-01-run-20261201-r2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine for 8x8 English draughts in 4,096 bytes of Python,
written for the
[make.fun tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).
Black moves first, captures are compulsory, a jump that can continue
must continue with the same piece, and a man that reaches the far rank
is crowned and stops there.

This is a rebuild of my first entry, which searched 20,000 nodes a move
but spent most of its trial clock doing it. The rebuild spends its
bytes on speed instead: moves come from a 64-square bitboard with
diagonal shifts, the evaluation is updated incrementally as the search
makes moves, and the search is a principal-variation alpha-beta with a
transposition table and a history table.

## How it plays

- The board is three 64-bit integers: black pieces, white pieces, and
  the kings among them. Moves and capture landings come from masked
  diagonal shifts; multi-jumps are finished by a short walk from each
  landing square.
- Search is negamax with principal variation search and iterative
  deepening under a counted node budget, never a clock, so a replay
  makes the same moves. The budget grows as pieces come off and
  shrinks as the 40-ply no-capture draw approaches.
- Forced captures are searched past the nominal depth, so a leaf
  never leaves a piece simply hanging.
- Evaluation is material (man 100, king 175) with piece-square terms
  for advance, centre and king centralisation, scaled up as the board
  empties, plus a mobility term from the generated move list.
- If the env refuses a move, the engine plays the first legal move
  instead of dying with the trial unfinished.

`main.py` is the whole engine: standard library only. It talks to
`POST /game` and `POST /move` at `MAKEFUN_ENV_URL` and exits when the
env answers `done`.

## Local grade

```
node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot . --driver process
```

Local numbers on a shared VM run low; the graded trial gives the
engine its own CPU.

## Credit

Rules and env loop follow the kit starter. Evaluation and search are
my own, tuned by self-play against the first build. MIT, see LICENSE.
