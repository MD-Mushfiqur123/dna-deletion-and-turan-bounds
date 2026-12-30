"""Clean-room independent verifier for all 16 new 2026-12-30 discoveries."""
import itertools
import json
import os
import numpy as np


def verify_del(n: int, t_del: int, words: list[list[int]]) -> bool:
    keep = n - t_del
    seen = set()
    for w in words:
        if len(w) != n:
            return False
        local = {tuple(w[p] for p in idxs) for idxs in itertools.combinations(range(n), keep)}
        if seen & local:
            return False
        seen |= local
    return True


def verify_girth5(n: int, edges: list[list[int]]) -> bool:
    adj = np.zeros((n, n), dtype=np.int64)
    for u, v in edges:
        if not (0 <= u < v < n):
            return False
        adj[u, v] = adj[v, u] = 1
    a2 = adj @ adj
    tr3 = int(np.sum(adj * a2))
    c4 = int(np.sum(a2[(adj == 0) & (~np.eye(n, dtype=bool))] > 1))
    return tr3 == 0 and c4 == 0


def verify_c6_free(n: int, edges: list[list[int]]) -> bool:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if not (0 <= u < v < n):
            return False
        adj[u].append(v)
        adj[v].append(u)
    for s in range(n):
        def dfs(curr, depth, visited_mask):
            if depth == 6:
                return curr == s
            for nxt in adj[curr]:
                if depth == 5 and nxt == s:
                    return True
                if nxt > s and not (visited_mask & (1 << nxt)):
                    if dfs(nxt, depth + 1, visited_mask | (1 << nxt)):
                        return True
            return False
        for nxt in adj[s]:
            if nxt > s and dfs(nxt, 1, (1 << s) | (1 << nxt)):
                return False
    return True


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    passed = 0
    for fn in ["data/dna_del_batch_new.json", "data/dna_del_batch2.json"]:
        items = json.load(open(os.path.join(base, fn), encoding="utf-8"))
        for it in items:
            ok = verify_del(it["n"], it["t"], it["words"])
            assert ok and len(it["words"]) == it["found_size"], f"Failed {it['name']}"
            print(f"[PASS] {it['name']}: size={len(it['words'])}")
            passed += 1

    g5 = json.load(open(os.path.join(base, "data/girth5_ext_56_60.json"), encoding="utf-8"))
    for k, it in g5.items():
        ok = verify_girth5(int(k), it["edge_list"])
        assert ok and len(it["edge_list"]) == it["edges"], f"Failed girth5 n={k}"
        print(f"[PASS] ex({k}, {{C3,C4}}) >= {it['edges']}")
        passed += 1

    c6 = json.load(open(os.path.join(base, "data/c6_ext_46_50.json"), encoding="utf-8"))
    for it in c6:
        ok = verify_c6_free(it["n"], it["edges_list"])
        assert ok and len(it["edges_list"]) == it["edges"], f"Failed c6 n={it['n']}"
        print(f"[PASS] ex({it['n']}, C6) >= {it['edges']}")
        passed += 1

    print(f"ALL {passed}/16 NEW WITNESSES VERIFIED PASS.")


if __name__ == "__main__":
    main()
