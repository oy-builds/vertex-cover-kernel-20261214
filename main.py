"""Exact minimum vertex cover sizes for a batch of undirected graphs.

Minimum vertex cover = N - maximum independent set, and a maximum
independent set of G is a maximum clique of the complement of G.  Each
connected component is solved with a Tomita-style branch and bound for
maximum clique on the complement graph: candidate sets are Python int
bitmasks, a greedy coloring of the candidates gives the upper bound,
and rotated greedy cliques seed the incumbent.  Components are solved
independently, which makes sparse/disconnected instances collapse.

Input (grading): the sole file in /input/<id>.in; answers go to
/output/<id>.out, one integer per line.  With no /input file present,
stdin/stdout are used instead (the brief's sample check).
"""

import os
import sys

sys.setrecursionlimit(10000)


def max_clique(cadj, k):
    """Size of a maximum clique in the graph with bitmask adjacency cadj."""
    full = (1 << k) - 1
    order = sorted(range(k), key=lambda x: -cadj[x].bit_count())

    # Incumbent: greedy cliques along rotations of the degree order.
    best = 0
    for start in range(8 if k > 8 else k):
        cand = full
        c = 0
        for t in range(k):
            v = order[t + start] if t + start < k else order[t + start - k]
            if cand >> v & 1:
                c += 1
                cand &= cadj[v]
                if not cand:
                    break
        if c > best:
            best = c
    if best == k:
        return k

    def expand(P, depth):
        nonlocal best
        # Greedy coloring of P: vs[i] has color cs[i]; a clique inside
        # the first i+1 colored vertices has size at most cs[i].
        vs = []
        cs = []
        vappend = vs.append
        cappend = cs.append
        uncolored = P
        color = 0
        while uncolored:
            color += 1
            avail = uncolored
            while avail:
                b = avail & -avail
                v = b.bit_length() - 1
                vappend(v)
                cappend(color)
                uncolored &= ~b
                avail &= ~b
                avail &= ~cadj[v]
        for i in range(len(vs) - 1, -1, -1):
            if depth + cs[i] <= best:
                return
            v = vs[i]
            newP = P & cadj[v]
            if newP:
                expand(newP, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            P &= ~(1 << v)

    expand(full, 0)
    return best


def cover_size(adj, n):
    """Exact minimum vertex cover size of one graph (bitmask adjacency)."""
    seen = 0
    total = 0
    for s in range(n):
        if seen >> s & 1:
            continue
        # Collect one connected component.
        stack = [s]
        seen |= 1 << s
        comp = []
        while stack:
            v = stack.pop()
            comp.append(v)
            nb = adj[v] & ~seen
            while nb:
                b = nb & -nb
                seen |= b
                stack.append(b.bit_length() - 1)
                nb ^= b
        k = len(comp)
        if k == 1:
            continue  # isolated vertex: never needed in a cover
        if k == n:
            full = (1 << k) - 1
            cadj = [full & ~adj[i] & ~(1 << i) for i in range(k)]
        else:
            idx = {v: i for i, v in enumerate(comp)}
            full = (1 << k) - 1
            cadj = [0] * k
            for i, v in enumerate(comp):
                m = 0
                nb = adj[v]
                while nb:
                    b = nb & -nb
                    m |= 1 << idx[b.bit_length() - 1]
                    nb ^= b
                cadj[i] = full & ~m & ~(1 << i)
        total += k - max_clique(cadj, k)
    return total


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[pos]
            v = nums[pos + 1]
            pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(cover_size(adj, n)))
    return "\n".join(out) + "\n"


def main():
    in_dir = "/input"
    name = None
    if os.path.isdir(in_dir):
        files = [f for f in os.listdir(in_dir) if f.endswith(".in")]
        if files:
            name = sorted(files)[0]
    if name is not None:
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join("/output", out_name), "w") as fh:
            fh.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
