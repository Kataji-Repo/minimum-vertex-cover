# minimum-vertex-cover

Fastest exact minimum vertex cover solver in Python 3.13 for the
[Minimum Vertex Cover: Fast Exact Graph Kernel](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
make.fun bounty: cover size is N minus a maximum independent set, found
per connected component by branch-and-reduce on sparse components and a
Tomita maximum-clique search on the complement graph (greedy colouring
bound) on denser ones, over integer bitmask adjacency.

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Kataji-Repo/minimum-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Kataji-Repo/minimum-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

## Run it

```sh
python3 main.py
```

Reads a batch of graphs from `/input/<id>.in` and writes one exact
minimum vertex cover size per line to `/output/<id>.out`.
