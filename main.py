"""Exact minimum vertex cover size for a batch of graphs (N <= 40, T <= 64).

Cover size = N - size of a maximum independent set (MIS). Each graph is
split into connected components; sparse components (average degree <= 2,
forests and near-forests) go to a branch-and-reduce search with degree
0/1 reductions, denser ones to a Tomita-style maximum-clique search on
the complement graph with a greedy colouring bound, seeded by a greedy
independent set. Adjacency is one Python int bitmask per vertex, so
duplicate edges collapse for free.
"""
import os
import sys

sys.setrecursionlimit(10000)


def branch_mis(adj, P):
    """MIS size of the subgraph induced by mask P, branch and reduce."""
    memo = {}

    def f(P):
        if not P:
            return 0
        got = memo.get(P)
        if got is not None:
            return got
        taken = 0
        while True:
            m = P
            vmax = -1
            dmax = -1
            reduced = False
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                d = (adj[v] & P).bit_count()
                if d == 0:
                    taken += 1
                    P ^= lsb
                    reduced = True
                    break
                if d == 1:
                    # some maximum independent set contains the leaf
                    taken += 1
                    P &= ~lsb & ~adj[v]
                    reduced = True
                    break
                if d > dmax:
                    dmax = d
                    vmax = v
            if not reduced or not P:
                break
        if not P:
            return taken
        vbit = 1 << vmax
        a = 1 + f(P & ~vbit & ~adj[vmax])
        b = f(P & ~vbit)
        r = a if a >= b else b
        memo[P] = r
        return taken + r

    return f(P)


def tomita_mis(adj, P, n):
    """MIS size via maximum clique on the complement, colouring bound."""
    comp = [0] * n
    m = P
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        m ^= lsb
        comp[v] = P & ~adj[v] & ~lsb
    # greedy independent set, lowest degree first, seeds the bound
    best = 0
    rest = P
    while rest:
        m = rest
        vmin = -1
        dmin = 99
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            d = (adj[v] & rest).bit_count()
            if d < dmin:
                dmin = d
                vmin = v
        best += 1
        rest &= ~(1 << vmin) & ~adj[vmin]
    best_box = [best]

    def expand(P, depth):
        # greedy colouring of the complement graph; bounds[i] caps any
        # clique that starts at verts[i] or earlier in this ordering
        verts = []
        bounds = []
        color = 0
        rest = P
        while rest:
            color += 1
            cand = rest
            while cand:
                lsb = cand & -cand
                v = lsb.bit_length() - 1
                cand ^= lsb
                rest ^= lsb
                verts.append(v)
                bounds.append(color)
                cand &= ~comp[v]
        for i in range(len(verts) - 1, -1, -1):
            if depth + bounds[i] <= best_box[0]:
                return
            v = verts[i]
            newP = P & comp[v]
            if newP:
                expand(newP, depth + 1)
            elif depth + 1 > best_box[0]:
                best_box[0] = depth + 1
            P &= ~(1 << v)

    expand(P, 0)
    return best_box[0]


def cover_size(adj, n):
    rest = (1 << n) - 1
    independent = 0
    while rest:
        seed = rest & -rest
        comp_mask = seed
        frontier = seed
        while frontier:
            nxt = 0
            m = frontier
            while m:
                lsb = m & -m
                nxt |= adj[lsb.bit_length() - 1]
                m ^= lsb
            frontier = nxt & rest & ~comp_mask
            comp_mask |= frontier
        rest &= ~comp_mask
        deg_sum = 0
        m = comp_mask
        while m:
            lsb = m & -m
            deg_sum += (adj[lsb.bit_length() - 1] & comp_mask).bit_count()
            m ^= lsb
        if deg_sum <= 2 * comp_mask.bit_count():
            independent += branch_mis(adj, comp_mask)
        else:
            independent += tomita_mis(adj, comp_mask, n)
    return n - independent


def solve(data):
    nums = iter(map(int, data.split()))
    t = next(nums, 0)
    out = []
    for _ in range(t):
        n = next(nums)
        m = next(nums)
        adj = [0] * n
        for _ in range(m):
            u = next(nums)
            v = next(nums)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(cover_size(adj, n)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        result = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as fh:
            fh.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
