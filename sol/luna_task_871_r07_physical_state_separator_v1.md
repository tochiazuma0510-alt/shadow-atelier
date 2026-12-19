# Luna Task 871 -- actual connection span to canonical separator v1

You are Luna.  Implement the next noncircular J3 boundary proved in
`sol/proof_r07_canonical_separator_joined_driver_v536.md`.  Read completely:

- that v536 paper;
- `sol/proof_r07_rho2_cegar_dual_decision_repair_v474.md`;
- `sol/proof_r07_actual_p1_physical_connection_adapter_v530.md`;
- the final v5 physical-connection producer/checker/workflow and its Sol(max)
  audit (Task874; do not promote a failed audit);
- `sol/sol_reply_824_audit_a0_v17_rho2_result_scope.md` and the final accepted
  rho2-v9 flat adapter/audit available when this task starts.

This task builds the complete initial physical connection span `S_0`, reduces
the fixed rho2, and either returns a connection-only MEMBER or the canonical
v536 separator.  It does not implement a dual orbit, scalar scan,
materializer, joined CEGAR loop, workflow, production run, A4, or cofinal
lift.  Do not use git/GHA/credentials or open production artifacts locally.

Create only:

1. `search/d972_r07_grade2_physical_state_separator_v1.py`;
2. `search/check_d972_r07_grade2_physical_state_separator_v1.py`;
3. `sol/luna_reply_871_r07_physical_state_separator_v1.md`.

## 1. Exact parents and public path

The public build/check CLIs accept an authenticated launch plus flat
connection and rho2 roots.  Fail closed unless the launch binds the exact GHA
run/attempt/head/artifact identity, exact candidate manifests and complete
file receipts, final accepted schemas/statuses, coordinate widths and orders,
and the corresponding independent-success/audit identities.  Do not accept
caller-supplied connection rows, rho2, ranks, leads, lambda or target result.

Read and authenticate all 8,059 connection instruction records and all
candidate store digests in one chronological pass.  Only records whose exact
kind is `connection` are offered to the physical state, but skipped lower
pivots remain authenticated and the final counts/EOF must match the manifest.
The rho2 input is exactly the accepted 48,384-trit packed/dense v9 endpoint
with its 32,260-coordinate lower-zero receipt.

## 2. File-backed physical state

Initialize an empty echelon in `P=F3^48384`.  For each lower-dependent
connection record in P1 offer order:

- read its 12,096-byte `top.bin` row at the declared offset;
- read its 2,015-byte P1 coefficient row at the declared offset;
- reduce both synchronously by existing physical pivots in insertion order;
- on a nonzero physical remainder, normalize and append one packed physical
  pivot and its identically transformed P1 coefficient row;
- on a dependent physical remainder, retain the exact reduction receipt but
  add no pivot.

Thus every stored pivot already expands directly into the 8,059 canonical P1
rows; do not add a second dense coefficient-over-connections layer.  Retain
the originating connection instruction and all physical reductions/scales so
v518 can recursively reach its P1 literal ancestry.

Use unbuffered positioned reads, one reusable packed pivot buffer per store,
and file-backed physical/P1 rows.  Resident state is lead/offset metadata plus
bounded buffers, not `rank x 48384` dense arrays.  Keep exact rolling heads,
safe checkpoints after whole offers, actual prior-checkpoint SHA, path-free
pins, nonzero Linux RSS and atomic final publication.  A genuine interruption
is `UNKNOWN_RESOURCE`; malformed or falsely completed input is `REJECTED`.

## 3. Target reduction and the canonical v536 separator

Reduce rho2 through the completed `S_0` in insertion order while recording
the exact pivot coefficients.

- If the remainder is zero, emit `ConnectionMember`: the target reduction,
  exact P1 coefficients obtained by the synchronized pivot coefficients, and
  full connection/P1 ancestry.  Independently replay all 48,384 coordinates.
- If nonzero, let `f` be its least nonzero coordinate.  Require `f` not to be
  a physical pivot lead.  Set every nonpivot lambda coordinate to zero except
  `lambda[f]=remainder[f]^-1`, then visit physical pivots in reverse insertion
  order and set each pivot coordinate by v536 equation (2.2).  Emit a sealed
  `Separator` binding S generation/head/rank, rho2, target reduction,
  remainder/f, packed lambda, and reverse-substitution transcript.  Directly
  require `lambda(S_i)=0` for every pivot and `lambda(rho2)=1`.

Do not call a generic nullspace solver or allocate a dense square matrix.

## 4. Independent checker and bounded release tests

The checker must not import producer executable helpers.  It independently
parses/authenticates both parents, reconstructs the complete physical
connection echelon, target reduction and terminal, and checks all packed rows,
coefficients, leads, scalars, normalizations, heads and all 48,384-coordinate
equalities.

Bounded public-path fixtures must include:

1. a physical-independent connection with leading scalar two;
2. a physically dependent connection;
3. a target in the span producing a genuine ConnectionMember and correct P1
   coefficients;
4. a target outside the span producing a genuine Separator by reverse
   substitution;
5. non-monotone numerical pivot leads, proving reverse **insertion** order is
   used;
6. stop/resume in a distinct absolute directory with byte-identical terminal;
7. separately resealed mutations of one top row, P1 coefficient, instruction
   ancestry, physical reduction coefficient, scale, lead, S head/generation,
   rho2, target remainder/free coordinate, lambda, and terminal kind; and
8. wrong parent schema/claim flags, missing/extra file, truncation and false
   EOF.

Measure actual callable packed-reduction and reverse-substitution throughput
on a bounded nontrivial rank fixture.  Report the honest worst envelope in
terms of the actual connection count `c<=8059`, namely at most
`c(c-1)/2` physical reductions plus one target reduction and one reverse pass.
Do not invent a production runtime claim.

Report exact commands, counters, memory/store ceilings and byte/LF/SHA-256
receipts. End with either

```text
R07_PHYSICAL_STATE_SEPARATOR_V1_IMPLEMENTED_AUDIT_REQUIRED
```

or the first honest blocker. Preserve

```text
ACTUAL_CONNECTION_STATE=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
cross_checked=false
verified=false
```
