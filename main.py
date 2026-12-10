import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

head, _, rest = data.partition(b"\n")
n_b, m_b = head.split()
n = int(n_b)
m = int(m_b)
del data, head

if n == 1:
    answer = 0
elif m < n - 1:
    answer = -1
elif m > 16 * n:
    # Dense graph: Kruskal stops after examining only a small prefix of
    # the sorted edges, so keep weights as byte tokens. With no leading
    # zeros, numeric order is (token length, token bytes): a stable sort
    # by bytes followed by a stable sort by length gives that order
    # without converting every weight. Endpoints are converted lazily,
    # only for edges actually examined.
    tokens = rest.split()
    del rest
    wt = tokens[2::3]
    order = sorted(range(m), key=wt.__getitem__)
    lens = list(map(len, wt))
    order.sort(key=lens.__getitem__)
    del lens

    parent = list(range(n))
    size = [1] * n
    taken_idx = []
    need = n - 1

    for i in order:
        j = 3 * i
        u = int(tokens[j])
        v = int(tokens[j + 1])
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        taken_idx.append(i)
        if len(taken_idx) == need:
            break

    if len(taken_idx) == need:
        answer = sum(map(int, map(wt.__getitem__, taken_idx)))
    else:
        answer = -1
else:
    # Sparse graph: parse all numbers with C-level map/slicing, sort edge
    # indices by weight (keys are the weight ints themselves), then run
    # Kruskal with inline union-find (union by size, path halving) and
    # stop as soon as the tree is complete. The total is summed at the
    # end, only when the graph turned out connected.
    nums = list(map(int, rest.split()))
    del rest
    us = nums[0::3]
    vs = nums[1::3]
    ws = nums[2::3]
    del nums
    order = sorted(range(m), key=ws.__getitem__)

    parent = list(range(n))
    size = [1] * n
    taken_idx = []
    need = n - 1

    for i in order:
        u = us[i]
        v = vs[i]
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        taken_idx.append(i)
        if len(taken_idx) == need:
            break

    if len(taken_idx) == need:
        answer = sum(map(ws.__getitem__, taken_idx))
    else:
        answer = -1

os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out", "w") as f:
    f.write(str(answer) + "\n")
