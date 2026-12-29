import itertools
import json
import os

base = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(base, "data", "discoveries.json"), encoding="utf-8"))

print("=== VERIFYING DELETION CODES ===")
for item in d["deletion_codes"]:
    words = [tuple(w) for w in item["codewords"]]
    n = item["n"]
    t_del = item["t_del"]
    keep = n - t_del
    assert len(words) == len(set(words)) == item["size"]
    seen = set()
    collisions = 0
    for w in words:
        local = {tuple(w[p] for p in idxs) for idxs in itertools.combinations(range(n), keep)}
        if seen & local:
            collisions += 1
        seen |= local
    print(f"  {item['name']:14s}: size={len(words):3d}, collisions={collisions}, PASS={collisions == 0}")
    assert collisions == 0

print("\n=== VERIFYING C6-FREE GRAPHS ===")
for item in d["c6_free_turan"]:
    n = item["n"]
    edges = item["edges_list"]
    adj = [[0] * n for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < v < n and adj[u][v] == 0
        adj[u][v] = adj[v][u] = 1
    nbrs = [[j for j in range(n) if adj[i][j]] for i in range(n)]
    has_c6 = False
    for u in range(n):
        for x1 in nbrs[u]:
            if x1 <= u: continue
            for x2 in nbrs[x1]:
                if x2 <= u or x2 == u: continue
                for x3 in nbrs[x2]:
                    if x3 <= u or x3 == u or x3 == x1: continue
                    for x4 in nbrs[x3]:
                        if x4 <= u or x4 == u or x4 == x1 or x4 == x2: continue
                        for x5 in nbrs[x4]:
                            if x5 <= u or x5 == u or x5 == x1 or x5 == x2 or x5 == x3: continue
                            if adj[x5][u]:
                                has_c6 = True
                                break
    print(f"  n={n:2d}: edges={len(edges):3d}, has_C6={has_c6}, PASS={not has_c6 and len(edges) == item['edges']}")
    assert not has_c6 and len(edges) == item["edges"]

print("\nALL 19 OBJECTS VERIFIED PASS.")
