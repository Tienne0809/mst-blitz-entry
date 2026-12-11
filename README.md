[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Tienne0809/mst-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Tienne0809/mst-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum spanning tree, fastest solver

Reads the only file in `/input/` (`<id>.in`: `n m`, then `m` lines
`u v w`), writes the exact minimum spanning tree total weight — or `-1`
when the graph is disconnected — to `/output/<id>.out`. Python 3
standard library only, exact integer arithmetic throughout (weights up
to `2^62 - 1`, totals may pass `2^63`).

## Approach

Kruskal with an inline union-find (union by size, path halving) that
stops as soon as `n - 1` tree edges are taken. Two parsing/sorting
paths, chosen by density:

- Sparse (`m <= 16n`): all numbers are parsed with C-level
  `map(int, data.split())` and strided slices split them into endpoint
  and weight lists. Edge indices are sorted by weight with
  `sorted(range(m), key=ws.__getitem__)`, so the sort compares the
  weight ints directly and no per-edge tuples are built. The total is
  summed at the end, only if the graph is connected.
- Dense (`m > 16n`): Kruskal examines only a small prefix of the
  sorted edges, so weights stay as byte tokens. With no leading zeros,
  numeric order is (token length, token bytes); a stable sort by token
  bytes followed by a stable sort by token length yields that order
  without converting every weight. Endpoints are converted lazily, only
  for edges actually examined, and only the taken weights are converted
  for the final sum.

Loops are skipped, parallel edges and equal weights need no special
handling, `n = 1` answers `0`, and `m < n - 1` answers `-1` from the
header alone.

## Measured

On synthetic replicas of the eight described test shapes (dense
390v/77,865e; repeated weights 27,720v/87,120e; chain 49,800v; star
39,600v; disconnected-by-one; loops + repeated edges; zeros + giants;
disconnected 49,800v), the in-process solve time summed to about
0.68 s across all eight shapes on the development VM (Python 3.12),
with the dense shape at about 64 ms. Correctness was checked against a
naive Kruskal on 307 cases including loops, parallel edges, zero and
`2^62 - 1` weights, disconnected graphs, `n = 1`, `m = 0`, and equal
weights, exercising both the sparse and dense paths.
