# Luna Task787: implement the targeted grade-two join core v1

Reply only to `sol/luna_reply_787_r07_targeted_grade2_join_core_v1.md`.
Implement only the files named in Section 6.  Do not run production, GHA,
git, or a large local computation.  Read every numbered section.

## 1. Mathematical and executable contract

Read completely:

- `sol/proof_r07_rho2_cegar_dual_decision_repair_v474.md`;
- `sol/sol_reply_626_reaudit_r07_rho2_targeted_dual_v474.md`;
- `sol/sol_reply_647_r07_task640_to_v474_grade2_launch_contract.md`;
- `sol/proof_r07_first_rung_witness_presentation_dovetail_v479.md`;
- `search/d972_r07_a0_fresh_precision2_endpoint_signature_v8.py` and
  `search/check_d972_r07_a0_fresh_precision2_endpoint_signature_v6.py`;
- `search/d972_r07_canonical_p1_dag_degree2_lift_v7.py` and its v4 workflow.

The core consumes two local, separately authenticated candidate directories:
the future checked Task640/v14 fresh-rho2 payload and the future successful
canonical-P1-v7 payload.  It must never invent their result-dependent hashes,
run ids, ranks, or terminal status.

## 2. Scope and required outcome

Implement the smallest executable targeted grade-two decision join permitted
by v474/Task647.  It must authenticate a canonical launch manifest supplied
by the caller, validate every parent file named there against exact size and
SHA-256, and then either:

- return `MEMBER` with an exact selected expression and complete ancestry
  through P1 instruction rows, followed by replay of all 48,384 coordinates;
- return `NONMEMBER` only with a complete separator receipt satisfying all
  v474 connection, four dual-closure, defect-pairing and EOF obligations; or
- return bounded `UNKNOWN_RESOURCE` for every cap/incomplete case.

If the complete production algorithm cannot yet be implemented from the two
current schemas, implement every prefix up to the first absent datum and fail
there with one exact `NOT_READY:<field-or-map>` reason.  Do not silently fall
back to the old full Task565 closure and do not claim an empty search is a
negative.

## 3. Parent/type boundary

The Task640 parent must have the exact v5 candidate schema, v6 checker marker,
12,096-byte packed rho2, 48,384-byte dense rho2, zero 32,260-byte lower row,
packing round trip, exact source/roots linkage, and false claim flags.  The
P1 parent must have the v7 producer's exact candidate schema, all 8,059 rows,
complete cache and instruction EOF receipts, rolling ancestry head, raw row
hashes, fixed prior-only reductions and false claim flags.  Candidate inputs
remain candidates; this new producer may not self-promote them.

Explicitly determine and encode the join key from a selected physical row to
its P1 instruction/origin ancestry.  If no such key exists, fail at that
first boundary and report the exact schemas/fields missing; do not guess.

## 4. Cost discipline

Use streaming/memmap/packed GF(3) rows.  Never retain a second dense
48,384-by-rank basis or four dense 36,288-square dual bases at once.  Keep raw
word-bearing descriptors separate from normalized pivot storage.  Charge
every durable and resident family against explicit caps.  No broad SELFTEST,
mutation farm, duplicate parent decoding, generic framework, retry matrix, or
workflow is requested.  Small fixtures must cover only: coefficient two,
packed arithmetic, raw-versus-normalized ancestry, strict rank increase,
MEMBER replay, and incomplete-NONMEMBER rejection.

## 5. Independence

The checker must not import the producer or a shared project helper.  It may
use only Python stdlib plus pinned NumPy.  It reconstructs the parent gates,
packed arithmetic, selected MEMBER coordinate equality or complete
NONMEMBER separator obligations independently.  Digest-only equality is not
enough for the terminal mathematical condition.

## 6. Authorized files and handoff

Create only:

- `search/d972_r07_targeted_grade2_join_v1.py`;
- `search/check_d972_r07_targeted_grade2_join_v1.py`;
- `sol/luna_reply_787_r07_targeted_grade2_join_core_v1.md`.

The reply must give exact byte/line/SHA-256 receipts, local bounded commands,
which production prefix is implemented, the first absent datum if any, and
an honest verdict `READY_FOR_HOSTILE_AUDIT` or `NOT_READY:<reason>`.  No
workflow/fire token is authorized until actual parent terminals and a hostile
audit exist.  `verified=false`.
