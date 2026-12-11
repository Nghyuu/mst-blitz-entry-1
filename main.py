import os

def main():
    inp = os.listdir("/input")[0]
    with open("/input/" + inp, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    out_id = inp[:-3] + ".out"
    if n == 1:
        with open("/output/" + out_id, "w") as f:
            f.write("0\n")
        return
    # Build (weight, u, v) triples, dropping loops. u sits at 2,5,8..,
    # v at 3,6,9.., w at 4,7,10.. in the flat number list.
    edges = [(w, u, v) for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3]) if u != v]
    if len(edges) < n - 1:
        with open("/output/" + out_id, "w") as f:
            f.write("-1\n")
        return
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Inline find with path halving for u.
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        # Inline find with path halving for v.
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    with open("/output/" + out_id, "w") as f:
        f.write(str(total if taken == need else -1) + "\n")

main()
