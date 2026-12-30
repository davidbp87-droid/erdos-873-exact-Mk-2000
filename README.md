# Erdős problem #873 — exact values of M_k(X) beyond X=1000 (finite partial result)

Signed: David Balsa <davidbp87@gmail.com>. Consent: yes — David authorised
this work and its submission under his name; he did not personally check the
computation. Produced with Muse Spark 1.3 (AI). No peer review.

## Problem

Erdős problem #873 asks: for every ε>0, does there exist k such that for every
increasing sequence A of positive integers and all large X, the number
F(A,X,k) of indices i with lcm(a_i,...,a_{i+k-1}) < X satisfies F(A,X,k) < X^ε?
The problem is open (teorth/erdosproblems, status open, no prize). This package
does **not** solve it and does not address the open range of ε. It is a finite
exact computation extending the previously published table of

  M_k(X) = max_A F(A,X,k)

(backlands420, EPAD submission kgda24, 2026-12-25, PARTIAL verdict 2026-12-26:
X<=1000, k=2..7; k=8 for X a multiple of 25 up to 1000; k=9 for X a multiple
of 50 up to 600).

## New exact values

| X | k | M_k(X) |
|---|---|--------|
| 1000 | 9 | 24 |
| 1500 | 7 | 30 |
| 2000 | 2 | 77 |
| 2000 | 3 | 41 |
| 2000 | 4 | 37 |
| 2000 | 5 | 36 |
| 2000 | 6 | 35 |
| 2000 | 7 | 34 |

(M_8(1000)=25 was already in the previous grid and is recomputed here as a
check.) Explicit witness sets A attaining each value are in
`data/results.json`; for k>=4 the divisor set of 1680 (resp. 1260, 840)
attains the bound, i.e. M_k(2000)=41-k for 4<=k<=7, M_7(1500)=30,
M_9(1000)=24.

## Method (exact, all overlaps)

A k-window W=(w_1<...<w_k) is *good* if lcm(W)<X. Only elements lying in good
windows matter. DP over good windows ordered by last element:
DP[W] = maximum number of good windows in a chain ending with W, where the
previous good window W' may share s elements with W for any s=0..k-1
(suffix of W' of length s = prefix of W of length s; s=0 means
last(W')<first(W)). Transitions are queried from hash maps keyed by s-tuples
plus a prefix maximum by last element; windows are generated grouped by last
element with lcm pruning via precomputed candidate bitsets, and a group is
inserted only after all its queries, so predecessors have strictly smaller
last element.

Exactness: every DP transition is realised by an actual set A (concatenate /
overlap-merge the chains; crossing windows only add to the count), so
DP[W]<=M_k(X). Conversely, in an optimal A, delete elements in no good window
and filler elements between disjoint successive good windows; successive good
windows then share s=0..k-1 elements, so the DP chain captures the optimum.
This closes the gap flagged in the EPAD review of the previous table, whose
write-up only justified extension (s=k-1) and restart (s=0).

## Verification

- C++ solver (`src/dp873.cpp`) reproduces the previous table at X=1000,
  k=2..7: 54,32,29,28,27,26, and at X=300, k=2..9: 28,19,17,16,15,14,13,12.
- Independent Python implementation (`src/second_implementation.py`):
  brute force over all subsets A⊆[1,X-1] for X<=16, k=2..6 agrees with a
  dict-based overlap DP; the Python DP also gives X=300, k=2..7 and
  X=1000, k=2..3 matching the table.
- `src/verify.py` checks every witness literally (count of k-windows with
  lcm<X equals the claimed M) and runs negative controls (inflated M and
  truncated witness must be rejected).
- `src/reconstruct.py` reconstructs optimal witnesses for (2000,2) and
  (2000,3) by parent pointers in the Python DP.
- Run `./run_tests.sh` for a clean-copy check (compiles the solver, recomputes
  X=300, k=2..9, verifies witnesses + negative controls, runs the second
  implementation). Solver logs for the headline cells are in `logs/`;
  `SHA256SUMS` covers all files.

## Novelty

See `NOVELTY.md` (searches dated 2026-12-30: EPAD/teorth December 2026,
Zenodo, DataCite, OEIS — teorth lists OEIS as N/A, so no entry/b-file/Links
exist to inspect; gaps declared there). A negative search is not a priority
claim.

## Caveats

Finite table only; no asymptotic content, no prize, not a complete solution.
Hash-map capacities in the solver are tuned by X (small/large); the algorithm
is identical for all cells. Runtimes in logs were under shared-machine load
with `nice -n 10`.
