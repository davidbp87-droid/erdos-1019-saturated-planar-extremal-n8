"""Exact extremal number for Erdos #1019, n=4..12, by MILP (HiGHS via scipy).
Maximise edges subject to: no K4, and no C_l + 2K1 join configuration
(cycle C_l, l>=3, plus two apices adjacent to every cycle vertex; apex-apex
edge unrestricted). Characterisation proved in README.md: a graph contains a
saturated planar subgraph on >=4 vertices iff it contains K4 or such a join.
Optimality is solver-trusted (HiGHS branch-and-bound, mip_rel_gap=0)."""
import itertools, sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def configs(n, ei):
    cons = [[ei[e] for e in itertools.combinations(S, 2)]
            for S in itertools.combinations(range(n), 4)]  # K4
    seen = set()
    for l in range(3, n - 1):
        for cyc in itertools.combinations(range(n), l):
            rest = [v for v in range(n) if v not in cyc]
            for ap in itertools.combinations(rest, 2):
                for perm in itertools.permutations(cyc[1:]):
                    if perm[0] > perm[-1]:
                        continue
                    order = (cyc[0],) + perm
                    es = []
                    for k in range(l):
                        a, b = order[k], order[(k + 1) % l]
                        es.append(ei[(min(a, b), max(a, b))])
                    for a in ap:
                        for v in cyc:
                            es.append(ei[(min(a, v), max(a, v))])
                    key = tuple(sorted(es))
                    if key not in seen:
                        seen.add(key); cons.append(es)
    return cons

def solve(n):
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    ei = {e: k for k, e in enumerate(edges)}; m = len(edges)
    cons = configs(n, ei)
    A = lil_matrix((len(cons), m), dtype=float)
    for r, es in enumerate(cons):
        for e in es: A[r, e] = 1
    ub = np.array([len(es) - 1 for es in cons], dtype=float)
    # symmetry breaking (valid by relabelling): degrees nonincreasing, x_01=1
    extra = []; extra_ub = []; extra_lb = []
    for v in range(n - 1):
        row = [0.0] * m
        for u in range(n):
            if u != v: row[ei[(min(u, v), max(u, v))]] += 1
            if u != v + 1: row[ei[(min(u, v + 1), max(u, v + 1))]] -= 1
        extra.append(row); extra_lb.append(0.0); extra_ub.append(np.inf)
    row = [0.0] * m; row[ei[(0, 1)]] = 1
    extra.append(row); extra_lb.append(1.0); extra_ub.append(1.0)
    A = __import__('scipy.sparse', fromlist=['vstack']).vstack([A.tocsr(), np.array(extra)])
    ub = np.concatenate([ub, extra_ub]); lb = np.concatenate([np.full(len(cons), -np.inf), extra_lb])
    t = time.time()
    res = milp(c=-np.ones(m), integrality=np.ones(m), bounds=Bounds(0, 1),
               constraints=LinearConstraint(A, lb, ub),
               options={"time_limit": 1800, "mip_rel_gap": 0})
    assert res.x is not None and res.status == 0, (n, res.status, res.message)
    E = [edges[k] for k in range(m) if res.x[k] > 0.5]
    formula = (n * n) // 4 + (n - 1) // 2
    print(f"n={n} vars={m} cons={len(cons)} optimum={len(E)} formula={formula} "
          f"match={len(E)==formula} time={time.time()-t:.1f}s witness={E}", flush=True)
    return len(E)

if __name__ == "__main__":
    for n in range(4, int(sys.argv[1]) + 1):
        solve(n)
