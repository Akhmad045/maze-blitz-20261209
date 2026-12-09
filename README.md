[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Akhmad045/maze-blitz-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Akhmad045/maze-blitz-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz: Fastest Python Solver

A fast exact shortest-path solver for batches of grid mazes — for the
[make.fun bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

Referral code: `4g7knchf`

## How it works

For each maze it finds the fewest 4-directional steps from `S` to `E`,
or `-1` if `E` cannot be reached, using a **bidirectional breadth-first
search** on a wall-padded flat grid: both searches expand level by level,
each round expanding the side whose frontier is smaller, and the search
stops the moment one side reaches a cell the other side already visited —
the sum of the two distances is the shortest path. Per-cell work is kept
minimal (one bytearray grid lookup plus plain-list distance lookups; no
`(row, col)` tuples, dicts, or sets in the hot path), and only `sys` and
`os` are imported so interpreter start-up stays small.

Local timings (this VM, wall time including Python start-up): the practice
test (`p1-practice`, 40 mazes, ~212,000 cells) runs in ~50 ms, well under
the 0.75 s cap per test.

## Run

```sh
python3 main.py                 # file mode: reads /input/<id>.in, writes /output/<id>.out
python3 main.py < sample.txt    # stdin mode: reads stdin, writes answers to stdout
```

Input format: first line `T` (1–64 mazes); each maze starts with `R C`,
followed by `R` lines of `C` characters (`.`, `#`, `S`, `E`). Output: one
line per maze, the fewest steps or `-1`. Deterministic — the same input
always produces byte-identical output. Standard library only, no network.

## Test

Against the kit's public examples (all three match the reference outputs
byte-for-byte) plus hand-built edge cases and randomized cross-checks
against an independent BFS oracle.

## License

MIT — see [LICENSE](LICENSE).
