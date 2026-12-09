#!/usr/bin/env python3
"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads a batch of mazes from /input/<id>.in (the only file in /input) and
writes one line per maze to /output/<id>.out: the fewest 4-directional steps
from 'S' to 'E', or -1 if unreachable. When /input holds no .in file it
reads stdin and writes stdout instead (the listing's sample check).

Algorithm: bidirectional breadth-first search on a wall-padded flat grid.
Both searches expand level by level; each round expands the side whose
frontier is smaller. Each side keeps its own distance list (plain Python
lists: indexing them is faster than array('i')). When one side enqueues a
cell the other side already visited, the answer is the sum of the two
distances. That first meeting is the shortest distance: the meeting vertex
on any shortest path is detected at the second side's visit to it, which
always happens before any longer meeting can be reported.

Per-cell work is kept minimal: one bytearray grid lookup plus list-distance
lookups, no (row, col) tuples, dicts or sets anywhere in the hot path.
Only `sys` and `os` are imported, so interpreter start-up stays small.
Deterministic: the same input always produces byte-identical output.
Standard library only; no network.
"""
import os
import sys


def solve_one(rows, R, C):
    W = C + 2
    grid = bytearray(b"#" * (W * (R + 2)))
    s = e = -1
    for r in range(R):
        row = rows[r]
        base = (r + 1) * W + 1
        grid[base:base + C] = row
        j = row.find(b"S")
        if j >= 0:
            s = base + j
        j = row.find(b"E")
        if j >= 0:
            e = base + j
    g = grid
    ds = [-1] * (W * (R + 2))
    de = [-1] * (W * (R + 2))
    ds[s] = 0
    de[e] = 0
    qs = [s]
    qe = [e]
    hs = he = 0
    while hs < len(qs) and he < len(qe):
        if len(qs) - hs <= len(qe) - he:
            d = ds[qs[hs]] + 1
            end = len(qs)
            while hs < end:
                u = qs[hs]
                hs += 1
                w = u - 1
                if g[w] != 35 and ds[w] < 0:
                    if de[w] >= 0:
                        return d + de[w]
                    ds[w] = d
                    qs.append(w)
                w = u + 1
                if g[w] != 35 and ds[w] < 0:
                    if de[w] >= 0:
                        return d + de[w]
                    ds[w] = d
                    qs.append(w)
                w = u - W
                if g[w] != 35 and ds[w] < 0:
                    if de[w] >= 0:
                        return d + de[w]
                    ds[w] = d
                    qs.append(w)
                w = u + W
                if g[w] != 35 and ds[w] < 0:
                    if de[w] >= 0:
                        return d + de[w]
                    ds[w] = d
                    qs.append(w)
        else:
            d = de[qe[he]] + 1
            end = len(qe)
            while he < end:
                u = qe[he]
                he += 1
                w = u - 1
                if g[w] != 35 and de[w] < 0:
                    if ds[w] >= 0:
                        return d + ds[w]
                    de[w] = d
                    qe.append(w)
                w = u + 1
                if g[w] != 35 and de[w] < 0:
                    if ds[w] >= 0:
                        return d + ds[w]
                    de[w] = d
                    qe.append(w)
                w = u - W
                if g[w] != 35 and de[w] < 0:
                    if ds[w] >= 0:
                        return d + ds[w]
                    de[w] = d
                    qe.append(w)
                w = u + W
                if g[w] != 35 and de[w] < 0:
                    if ds[w] >= 0:
                        return d + ds[w]
                    de[w] = d
                    qe.append(w)
    return -1


def main():
    in_dir = os.environ.get("MAZE_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAZE_OUTPUT_DIR", "/output")
    ins = [f for f in os.listdir(in_dir) if f.endswith(".in")] if os.path.isdir(in_dir) else []
    if ins:
        name = sorted(ins)[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        out_path = os.path.join(out_dir, name[:-3] + ".out")
    else:
        data = sys.stdin.buffer.read()
        out_path = None
    toks = data.split()
    t = int(toks[0])
    idx = 1
    out = []
    for _ in range(t):
        R = int(toks[idx])
        C = int(toks[idx + 1])
        idx += 2
        rows = toks[idx:idx + R]
        idx += R
        out.append(str(solve_one(rows, R, C)))
    blob = ("\n".join(out) + "\n").encode()
    if out_path:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(blob)
    else:
        sys.stdout.buffer.write(blob)


if __name__ == "__main__":
    main()
