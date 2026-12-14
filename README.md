[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![make.fun rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/oy-builds/vertex-cover-kernel-20261214/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![make.fun reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/oy-builds/vertex-cover-kernel-20261214/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

# Minimum Vertex Cover: Fast Exact Graph Kernel

Exact minimum vertex cover sizes for a batch of up to 64 undirected
graphs (N <= 40) in pure Python, least CPU wins.

## Approach

Minimum vertex cover = N - maximum independent set, and a maximum
independent set of G is a maximum clique of the complement of G. Each
connected component is solved independently with a Tomita-style branch
and bound for maximum clique on the complement graph:

- candidate sets are Python int bitmasks, so intersection and removal
  are single big-int operations;
- a greedy coloring of the candidate set gives the branch-and-bound
  upper bound (a clique can take at most one vertex per color class
  beyond the current depth);
- rotated greedy cliques along the degree order seed a strong
  incumbent before branching, which prunes most of the tree;
- component decomposition makes sparse and disconnected instances
  collapse, and isolated vertices are never counted.

The solver is exact and deterministic: it always returns the true
optimum, validated against brute force on thousands of small graphs
and against all public examples from the kit.

## I/O

Grading: reads the sole batch file `/input/<id>.in` and writes one
integer per line to `/output/<id>.out`. With no `/input` file
present it falls back to stdin/stdout, so the brief's sample check
(`python3 main.py < sample.txt`) also works.

Input: line 1 is T; each graph is `N M` followed by M lines `u v`.
Output: the exact minimum vertex cover size of each graph, one per line.

## License

MIT — see LICENSE.
