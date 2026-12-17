# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/pamahorl99/makefun-maze-fastest-20261217/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/pamahorl99/makefun-maze-fastest-20261217/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fast Python 3.13 maze shortest-path solver: it reads every maze in the
input file and writes the number of moves in a shortest path from `S` to
`E` (or `-1` when unreachable), one answer per maze. The search is a
bidirectional breadth-first search that always expands the smaller
frontier a whole level at a time, over a byte grid translated in C so
open cells are `1` and walls and row-ending newlines are `0` — the
newlines double as side walls and one padded row above and below removes
every bounds check from the hot loop. Open grids, straight corridors and
adjacent `S`/`E` are answered directly without searching.

## Run

The grader runs `python3 -P -s main.py`; the program reads the single
file in `/input/` and writes the matching file in `/output/`. Locally,
pass an input file to print the answers instead:

```sh
python3 -P -s main.py input.in
```

Built for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).
Join make.fun with my referral link: https://make.fun/?ref=04y4052n
