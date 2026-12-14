import os


def solve_graph(n, adj):
    closed = [adj[i] | (1 << i) for i in range(n)]
    alive = 0
    for i in range(n):
        if adj[i]:
            alive |= 1 << i
    answer = 0
    while alive:
        seed = alive & -alive
        comp = seed
        frontier = seed
        color_a = seed
        color_b = 0
        bipartite = True
        side_a = True
        while frontier:
            nxt = 0
            f = frontier
            while f:
                lsb = f & -f
                nxt |= adj[lsb.bit_length() - 1]
                f ^= lsb
            if bipartite and nxt & (color_a if side_a else color_b):
                bipartite = False
            nxt &= alive & ~comp
            if side_a:
                color_b |= nxt
            else:
                color_a |= nxt
            comp |= nxt
            frontier = nxt
            side_a = not side_a
        alive &= ~comp
        if bipartite:
            left = []
            m = color_a
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                left.append(((adj[v] & color_b).bit_count(), v))
                m ^= lsb
            left.sort()
            match_to = [-1] * n
            seen = [0] * n
            stamp = 0

            def augment(v):
                nb = adj[v] & color_b
                while nb:
                    lsb = nb & -nb
                    u = lsb.bit_length() - 1
                    nb ^= lsb
                    if seen[u] == stamp:
                        continue
                    seen[u] = stamp
                    w = match_to[u]
                    if w < 0 or augment(w):
                        match_to[u] = v
                        return True
                return False

            matched = 0
            for _, v in left:
                stamp += 1
                if augment(v):
                    matched += 1
            answer += matched
            continue
        memo = {}

        def alpha(mask):
            add = 0
            while mask:
                leaf = -1
                best_v = 0
                best_d = -1
                m = mask
                while m:
                    lsb = m & -m
                    v = lsb.bit_length() - 1
                    d = (adj[v] & mask).bit_count()
                    if d <= 1:
                        leaf = v
                        break
                    if d > best_d:
                        best_d = d
                        best_v = v
                    m ^= lsb
                if leaf >= 0:
                    add += 1
                    mask &= ~closed[leaf]
                    continue
                break
            if not mask:
                return add
            got = memo.get(mask)
            if got is not None:
                return add + got
            take = alpha(mask & ~closed[best_v]) + 1
            skip = alpha(mask & ~(1 << best_v))
            rest = take if take >= skip else skip
            memo[mask] = rest
            return add + rest

        answer += comp.bit_count() - alpha(comp)
    return answer


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        nums = list(map(int, fh.read().split()))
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
        out.append(str(solve_graph(n, adj)))
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as fh:
        fh.write("\n".join(out) + "\n")


main()
