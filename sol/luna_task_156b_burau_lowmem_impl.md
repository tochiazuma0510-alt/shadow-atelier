# Luna task 156b — implement exact low-memory GF(5) Burau producer

Implement a versioned exact producer that avoids the degree-3161 combined
permutation group which exhausted 12GB in run 32043312123.

Authorized files:

- `search/d972_b4_burau_fiber_v3.py`
- `sol/luna_reply_156b_burau_lowmem_impl.md`

Do not edit v1/v2, any workflow, or other files.  Do not run a full local
q=5 computation, local GAP, commit, push, or dispatch.  Lightweight Python
selftests are allowed.

Requirements:

1. Reconstruct the frozen 36-point roof and five literal A.18 Burau blocks
   independently as exact tuple elements `(roof, five 4x4 matrices mod q)`;
   never materialize a `36+5q^4` permutation.
2. Compute `H'` and `K=ker(H'->P)` by a mathematically complete finite
   presentation/Schreier or equivalent exact algorithm.  No word bound,
   random sampling, cap promoted to a verdict, or assumed kernel order.
3. Retain exact common-word provenance and all 972 frozen word/key replays.
   Enumerate every element of K and every exact fiber; evaluate the same paper
   convention defect as v2 directly on 4x4 matrices.
4. Support q=3 and q=4 calibration as well as preregistered q=5 a=2/4.  Full
   q=3/q=4 calibration must reproduce the frozen values in task 156a before a
   q=5 receipt can be admissible.  A `--self-test` mode must remain lightweight.
5. Emit a new fail-closed v3 receipt with explicit algorithm/presentation or
   Schreier completeness evidence, group orders, kernel generators/elements,
   every row count/witness, hashes, progress markers, and candidate-only
   status.  All-pass stays UNKNOWN; resource stop stays UNKNOWN_RESOURCE.
6. Keep memory bounded enough for a standard public GHA runner.  Document
   asymptotic/time-memory risks and exact commands/hashes in the reply.

If a complete implementation cannot be achieved, do not fake it: return the
smallest exact missing lemma/API and any safe partial code clearly marked
nonterminal.
