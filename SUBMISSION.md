# Submission — Erdős #1019 — exact extremal check n<=8 for saturated planar subgraphs

Problem: a planar graph on m vertices with 3m-6 edges is saturated.
Does every n-vertex graph with floor(n^2/4)+floor((n+1)/2) edges
contain a saturated planar subgraph on >3 vertices? **Proved
affirmative by Simonovits** (PhD thesis; summary and proof by Cambie
in erdosproblems.com comments): such a graph contains K4 or
C_l+2K1 (join) for some l>=3, and at floor(n^2/4)+floor((n-1)/2)
edges a graph with no saturated planar subgraph on >=4 vertices is
the join of a tree T_{n1} and an independent set n2 K1,
0<=n1-n2<=2. Prize: none; erdosproblemaday checked 2026-12-26:
"NOBODY HAS SENT US AN ATTEMPT YET". This package does not solve the
problem and claims no prize; it is a finite computational
verification (partial).

## Claim (exact, solver-trusted optimality)

For n=4..8, the maximum number of edges in an n-vertex graph
containing no K4 and no C_l+2K1 join configuration (l>=3, two apices
adjacent to every cycle vertex, apex-apex edge unrestricted) equals
floor(n^2/4)+floor((n-1)/2) = 5,8,11,15,19 for n=4..8,
computed by MILP (HiGHS via scipy, mip_rel_gap=0; optimality is
solver-trusted, no DRAT-style certificate). Witnesses in
`results1019.txt`. This matches Simonovits' formula; it is not
claimed that every saturated planar graph contains K4 or C_l+2K1 —
the MILP forbids exactly those configurations, as in Simonovits'
conclusion. The tree+independent join witness family (formula many
edges, no K4/C_l+2K1) is verified directly for n<=20 in verify.py.

## Novelty (dated searches 2026-12-26, not a priority proof)

No December-2026 Zenodo/DataCite/arXiv claim for #1019 located; OEIS
search by the extremal values found only the known formula context.
The formula itself is Simonovits', not new.

## Method and verification

`solve1019.py` (all forbidden configurations enumerated as MILP
constraints, degree-order symmetry breaking; n=9 did not close in
280s and n=10 all-configurations hit time/memory limits in pilot,
so n>=9 is not claimed), `./run.sh` (nice -n 10). `verify.py`: brute force over
all graphs n<=6, witness-family check n<=20, planted K4 and C5+2K1
negative controls, MILP witnesses rechecked. Clean-copy test in
`clean_copy.log`.

## Authorship, consent and disclosure

Signed: David Balsa <davidbp87@gmail.com>. Publish consent: yes.
This package was produced with Muse (Meta) Spark 1.3 under David's
authorisation; David authorised the work but did not personally check
the mathematics. No human peer review. Local package only at time of
writing: not published, no email sent.

Intended repository (not created): https://github.com/davidbp87-droid/erdos-1019-saturated-planar-extremal-n8
