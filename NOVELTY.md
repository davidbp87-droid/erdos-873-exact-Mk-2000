# Novelty search (2026-12-30, before computing the extension and rechecked before publishing)

- teorth/erdosproblems `data/problems.yaml`, #873: status open, prize "no",
  OEIS ["N/A"], forum posts 10. No OEIS sequence is linked, so there is no
  OEIS entry, Links section, or b-file to inspect for M_k(X); this is recorded
  explicitly rather than treated as a negative search.
- Erdős Problem a Day (EPAD) #873: latest submission found is backlands420,
  2026-12-25, PARTIAL verdict 2026-12-26 (submission kgda24): exact M_k(X) for
  X<=1000, k=2..7; k=8 for X a multiple of 25 up to 1000; k=9 for X a multiple
  of 50 up to 600 (6,046 values). The EPAD July 2026 working report had
  X in {10,20,30,40,50}, k=2..6. No EPAD submission with X>1000, M_7(1500),
  M_8(1000) as a new cell beyond the stated grid, or M_9(1000) was found.
  Note: the reviewer flagged that the backlands420 write-up did not justify
  exactness for overlaps sharing 1..k-2 elements; the present DP handles all
  overlaps s=0..k-1 and reproduces their X=1000, k=2..7 values
  (54,32,29,28,27,26) and X=300, k=2..9 values (28,19,17,16,15,14,13,12).
- Zenodo search "Erdos 873" (2026-12-30): December 2026 records are theory
  notes (2026-12-02 bounded-omega case; 2026-12-04 finite-VC-dimension case);
  no M_k(X) table extension in the results returned.
- DataCite API title query "Erdos 873" (2026-12-30): 0 records.
- Web search for "M_k(2000)" / "M_7(1500)" (2026-12-30): only the EPAD
  report/submission and the Zenodo theory notes above.

Gaps: the erdosproblems.com forum thread (10 posts) was not read (the site
excludes AI agents); Zenodo/DataCite searches are keyword/title based and may
miss records without "873" in the title; a negative search is not a priority
claim. If any value here was already known, the contribution reduces to an
independent exact recomputation with an all-overlaps DP and explicit witnesses.
