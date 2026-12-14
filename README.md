# Tutup Simpul

An exact minimum vertex cover solver for the
[make.fun](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
bounty "Minimum Vertex Cover: Fast Exact Graph Kernel".

![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)
![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Wanxt27/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd-entry/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Wanxt27/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd-entry/reward.svg)

Method: adjacency as Python int bitmasks, duplicate edges folded by OR.
Each graph is split into connected components. A bipartite component is
answered exactly by Koenig's theorem with a maximum matching (Kuhn's
algorithm). Any other component first sheds leaves (a vertex of degree
at most one belongs to some maximum independent set), then its maximum
independent set is found as a maximum clique of the complement graph by
a Tomita-style branch and bound: greedy colouring of the complement,
whose colour classes are cliques of the original graph, bounds every
branch, seeded by a greedy independent set. The cover size is the
component size minus the independent set size. Pure Python 3.13
standard library, deterministic, no network.

Run: `python3 -P -s main.py` — reads the only file in `/input` and
writes the answers, one integer per graph, to `/output/<id>.out`.
