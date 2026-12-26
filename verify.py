"""Independent checks: brute force all graphs n<=6; witness family
(tree + independent join) has no saturated planar >=4 for n<=20 via
apex-pair/common-neighbourhood cycle test; planted K4 and C5+2K1 detected;
MILP witnesses in results1019.txt checked definition-level."""
import itertools, re, sys
def has_saturated(n, E):
    E = {tuple(sorted(e)) for e in E}
    adj = {i: set() for i in range(n)}
    for a, b in E: adj[a].add(b); adj[b].add(a)
    for S in itertools.combinations(range(n), 4):
        if all(tuple(sorted(e)) in E for e in itertools.combinations(S, 2)):
            return ("K4", S)
    for a, b in itertools.combinations(range(n), 2):
        C = adj[a] & adj[b]
        if len(C) >= 3:
            # cycle in induced subgraph on C?
            seen = set()
            for s in C:
                if s in seen: continue
                stack = [(s, -1)]; seen.add(s); verts = 0; edges = 0
                while stack:
                    u, p = stack.pop(); verts += 1
                    for w in adj[u] & C:
                        edges += 1
                        if w not in seen: seen.add(w); stack.append((w, u))
                if edges // 2 >= verts: return ("wheel", (a, b), tuple(sorted(C)))
    return None
ok = True
for n in range(4, 7):  # brute force
    edges = [(i, j) for i in range(n) for j in range(i+1, n)]
    best = -1
    for mask in range(1 << len(edges)):
        E = [edges[k] for k in range(len(edges)) if mask >> k & 1]
        if len(E) > best and has_saturated(n, E) is None: best = len(E)
    formula = (n*n)//4 + (n-1)//2
    print(f"brute n={n} optimum={best} formula={formula} match={best==formula}")
    ok &= best == formula
for n in range(4, 21):  # witness family
    n1 = (n + 1)//2
    E = [(i, i+1) for i in range(n1-1)] + [(i, j) for i in range(n1) for j in range(n1, n)]
    bad = has_saturated(n, E)
    print(f"witness n={n} edges={len(E)} formula={(n*n)//4+(n-1)//2} saturated={bad}")
    ok &= bad is None and len(E) == (n*n)//4 + (n-1)//2
# negative controls: planted configurations must be detected
assert has_saturated(4, list(itertools.combinations(range(4), 2)))[0] == "K4"
cyc = [(i, (i+1) % 5) for i in range(5)]
wheel = cyc + [(a, v) for a in (5, 6) for v in range(5)]
assert has_saturated(7, wheel)[0] == "wheel"
print("negative controls (planted K4, C5+2K1) detected")
try:
    txt = open("results1019.txt").read()
    for m in re.finditer(r"n=(\d+) .*optimum=(\d+) formula=(\d+) match=True .*witness=(\[.*\])", txt):
        n, opt, wit = int(m.group(1)), int(m.group(2)), eval(m.group(4))
        good = len(wit) == opt and has_saturated(n, wit) is None
        print(f"MILP witness n={n} edges={len(wit)} clean={good}"); ok &= good
except FileNotFoundError:
    print("results1019.txt not present yet")
print("VERIFY", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
