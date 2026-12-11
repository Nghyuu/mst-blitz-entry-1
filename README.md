[![badge](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Nghyuu/mst-blitz-entry-1/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Nghyuu/mst-blitz-entry-1/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — Fastest Solver

A fast exact minimum spanning tree solver in pure Python 3.13 (standard library only).

## How it works

Kruskal's algorithm: read the whole input file as bytes and convert it to integers in one fast pass, build `(weight, u, v)` triples while dropping loops, sort the edges by weight, then grow the tree with an iterative union-find (path halving, union by size, no recursion). It stops as soon as `n - 1` tree edges are taken and answers `-1` when fewer than `n - 1` edges join. All weights and the total are exact Python integers — nothing is ever converted to float, so answers past 2^63 come out in full.

## Run

```sh
python3.13 main.py
```

For each test the program reads the graph from `/input/<id>.in` (the only file in `/input`) and writes its answer to `/output/<id>.out`: one line, the total weight of a minimum spanning tree, or `-1` when the graph is not connected. A one-vertex graph is connected and its answer is `0`.
