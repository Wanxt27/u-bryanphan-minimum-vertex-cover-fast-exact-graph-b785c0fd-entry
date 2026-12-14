import os


def alpha(adj, comp, n):
    # Maximum independent set of G[comp] = maximum clique of the complement.
    # Tomita-style branch and bound: greedy colouring of the complement
    # (colour classes are cliques of G) bounds every branch.
    # Leaf reduction first: a vertex of degree at most 1 is in some
    # maximum independent set, together with neither of its neighbours.
    add = 0
    while comp:
        leaf = -1
        m = comp
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            if (adj[v] & comp).bit_count() <= 1:
                leaf = v
                break
            m ^= lsb
        if leaf < 0:
            break
        add += 1
        comp &= ~(adj[leaf] | (1 << leaf))
    if not comp:
        return add
    cadj = [0] * n
    m = comp
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        cadj[v] = comp & ~adj[v] & ~lsb
        m ^= lsb
    # Greedy incumbent: repeatedly take a vertex of most complement
    # neighbours left (fewest G-neighbours), a maximal independent set.
    best = add
    cand = comp
    while cand:
        bv = -1
        bd = -1
        mm = cand
        while mm:
            lsb = mm & -mm
            v = lsb.bit_length() - 1
            d = (cadj[v] & cand).bit_count()
            if d > bd:
                bd = d
                bv = v
            mm ^= lsb
        best += 1
        cand &= cadj[bv]

    def expand(P, depth):
        nonlocal best
        classes = []
        p = P
        while p:
            avail = p
            cls = 0
            while avail:
                lsb = avail & -avail
                cls |= lsb
                p &= ~lsb
                avail &= ~lsb
                avail &= ~cadj[lsb.bit_length() - 1]
            classes.append(cls)
        for ci in range(len(classes) - 1, -1, -1):
            if depth + ci + 1 <= best:
                return
            cls = classes[ci]
            while cls:
                lsb = cls & -cls
                new_p = P & cadj[lsb.bit_length() - 1]
                if new_p:
                    expand(new_p, depth + 1)
                elif depth + 1 > best:
                    best = depth + 1
                P &= ~lsb
                cls &= ~lsb
                if depth + ci + 1 <= best:
                    return

    expand(comp, add)
    return best


def solve_graph(n, adj):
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
        if not bipartite:
            answer += comp.bit_count() - alpha(adj, comp, n)
            continue
        # Bipartite component: Koenig, cover = maximum matching (Kuhn).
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

        for _, v in left:
            stamp += 1
            if augment(v):
                answer += 1
    return answer


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    pos = 1
    out = []
    append = out.append
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        end = pos + 2 * m
        for i in range(pos, end, 2):
            u = nums[i]
            v = nums[i + 1]
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        pos = end
        append(str(solve_graph(n, adj)))
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as fh:
        fh.write("\n".join(out) + "\n")


main()
