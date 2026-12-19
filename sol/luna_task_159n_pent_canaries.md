# Luna task 159n — corrected pentagon-interleave canaries

## 0. Role, author separation, and scope

This is the implementation successor to Sol mail 159n.  Read `AGENTS.md`, the full
mail `ops/inbox_codex/sol_task_159n_pent_interleave.txt`, and Sol reply §22 before
acting.  The original `W_2=gamma_4(PB4) PB4^2` proposal is mathematically invalid
as a class-3 window and MUST NOT be executed or relabelled as a passing canary.

Use two authors/sessions with a strict firewall:

1. a producer may implement the finite quotient, enumerate the registered universes,
   and write a receipt plus execution manifest;
2. an independent checker may receive only the immutable receipt/manifest paths,
   bytes, and SHA-256 values.  It must not open or import producer source/helpers.

No git, workflow, GHA dispatch, es7ops, or live dovetail mutation is authorized by
this task.  If local GAP is needed, use `gap.ps1`.  If the environment blocks it,
return the exact blocker; do not replace measurements by expected values.

Suggested versioned outputs (the implementing session may bump the version, never
overwrite a frozen artifact):

- producer: `search/d972_pent_interleave_canary_producer_v1.py` and/or a `.g` driver;
- receipt: `search/certs/d972_pent_interleave_canary_v1_20260823.json`;
- manifest: `search/certs/d972_pent_interleave_canary_manifest_v1_20260823.json`;
- checker: `crosscheck/check_d972_pent_interleave_canary_v1.py`;
- verdict: `crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_v1_20260823.json`;
- report: `sol/luna_reply_159n_pent_canaries.md`.

## 1. Frozen corrections — failure to enforce any one is a hard stop

### 1.1 Literal 2008 residual and multiplication order

PDF `papers/dolgushev-2008.00066-gt-shadows-original.pdf`, printed p.13,
equation (2.20), reads

```text
phi234(f) phi1,23,4(f) phi123(f)
  = phi1,2,34(f) phi12,3,4(f).
```

Use the literal `RHS^-1 * LHS` residual

```text
Dpap(f) = phi12,3,4(f)^-1 * phi1,2,34(f)^-1
          * phi234(f) * phi1,23,4(f) * phi123(f).
```

The reversed word printed in scratchpad §9.1 is superseded.  Include a mandatory
wrong-order mutant using that reversed word and require a noncommuting discriminator;
mere agreement on a deletion-blind or identity case is insufficient.

The exact deletion proof is already pinned in
`sol/luna_reply_157be_brunnian_c2_bridge.md`: all four deletions cancel using only
`f(1,w)=f(w,1)=1`.  Recheck the five substitutions independently from printed
p.49 (A.18), but do not treat deletion as a nullary operad operation: the 2008 paper
does not state that rule.  Define the ordinary pure-braid forgetful maps explicitly
on all six `x_ij` generators.

### 1.2 Original W2 is forbidden

For every group `G`, `G/G^2` has exponent 2 and therefore is abelian, so
`gamma_2(G) <= G^2`.  Hence

```text
gamma_4(PB4) PB4^2 = PB4^2,
PB4 / (gamma_4(PB4) PB4^2) = (C2)^6.
```

It has class 1, not class 3.  Similarly the proposed F2 quotient has order 4,
not 32, and the PB3 quotient has order 8, not 64.  Emit an explicit
`ORIGINAL_W2_REJECTED_EXPONENT2_COLLAPSE` record; never emit a PENT-WINDOW pass
for this quotient.

### 1.3 Raw Lie-kernel rank is calibration only

The combined degree-3 deletion map has source dimension 10 and target dimension
at most `4*2=8`; its kernel therefore has dimension at least 2 over every field.
Consequently the mail's zero branch for this raw matrix is impossible.  Rebuild the
matrix independently over F2 and F3, record rank, kernel dimension, a canonical
basis, and deletion-matrix digests, but label the result `RAW_LIE_CALIBRATION_ONLY`.
It does not prove survival in a quotient that also imposes power relations.

## 2. Correct class-3 finite windows

Use the fourth Zassenhaus/dimension subgroup, not `gamma_4 G^p`:

```text
D4p(G) = product_{i*p^j >= 4} gamma_i(G)^(p^j).
```

In particular, with redundant factors optionally retained in the receipt,

```text
D4_2(G) = G^4 gamma_2(G)^2 gamma_4(G),
D4_3(G) = G^9 gamma_2(G)^3 gamma_4(G).
```

Start with `p=2`.  Construct exact pc presentations for

```text
Q4p = PB4 / D4p(PB4),
Q3p = PB3 / D4p(PB3),
Q2p = F2  / D4p(F2),
```

including marked generators, all braid relations, orders, lower-central and
Zassenhaus factors, four deletion maps, and the image of the integral Brunnian
degree-3 lattice.  Do not infer group orders from `dim t_n=(...,10)` alone.  The
existing audit `sol/sol_reply_06_audit.md` pins the calibration
`|F2/D4_2(F2)|=128`; reproduce it without importing its computational helper.

The actual canary-1 PASS condition is:

```text
the image of Brun_4 in Q4p is nontrivial,
and its degree-3 deletion-kernel image is nonzero,
with a concrete nonidentity word and four exact deletion checks.
```

If corrected `p=2` is zero, repeat with corrected `p=3`.  If both are zero, return
their exact receipts and a measured cost table.  Do NOT infer that all class-3
primes are zero and do NOT jump directly to the old `7^41` class-4 window; a later
prime (at least p=5) remains logically possible.

## 3. Canary 2 — two distinct questions, both must be reported

### 3.1 Instrument canary (small exhaustive universe)

In `Q2p=F2/D4p(F2)`, enumerate every element of its commutator subgroup exactly
once and evaluate `Dpap(f)` in `Q4p`.  This is an algebraic over-universe, not a
claim that every commutator element is charming.  Record the full defect histogram,
nonzero image set, canonical first nonzero word (if any), and a coverage digest.

- all defects zero means this finite class-3 instrument is globally blind on every
  charming input represented inside this over-universe;
- one nonzero defect proves only algebraic sensitivity on a commutator input.

Separately enumerate all finite `(m,f)` pairs at this quotient, enforce the literal
two hexagons, charming, and onto gates, and record the exact surviving subset.  Only
a nonzero `Dpap` in that gated subset is an actual charming witness.  Bind the `m`
residue range, pair count, gate counts, and no-omission/no-duplicate digest.

Evaluating one arbitrary shadow is not a global zero test.  In particular `f=1` is
a real charming shadow and always has zero defect.

### 3.2 Fixed-target fibre canary (row 36)

Keep the 159m seed fixed at zero-based row 36.  Do not assume
`M_F2 <= D4p(F2)`: test this containment separately for each `p`.  For `p=2` it is
already explicitly false.  Pin
`ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json`
(231,570 bytes, SHA-256
`3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72`)
and independently replay the two `Q0` marked permutation orders as `(18,18)`.
Thus `ord(q_M(x))=18`, hence
`x^18 in M_F2`, whereas its exponent sum is `18 mod 4 != 0`, so
`x^18 notin D4_2(F2)`.  For `p=3`, report the measured containment result rather
than extrapolating.  If containment fails, the M-coset word is not invariant in
`Q2p`; even if containment holds, one archived-word evaluation is still not a
full-fibre result.  It is always `REPRESENTATIVE_ONLY` and may not trigger a stop.

For the bootstrap rung `K1=K^(36) cap N_S4`, form a typed refinement contained in
`K1 cap D4p(PB3)`.  It must be isolated.  Either prove isolation independently, or
use the paper construction `(K1 cap D4p(PB3))^diamond` and measure the resulting
index; do not retain the naive index bound after applying `diamond` without proof.

Materialize the complete raw reduction fibre above row 36.  For every candidate,
check independently:

1. the two literal gentle hexagons;
2. charming and onto;
3. reduction to the exact row-36 key;
4. `Dpap(f)` in `Q4p` using the same representative and frozen order.

`CLAIM-COVER-PENT-CANARY-2` must bind candidate count, evaluated count, no
omission/duplicate, parent/refinement/seed digests, all rejection reasons, and the
complete defect histogram.  A pentagon-negative result requires `Dpap(f) != 1`
for every candidate in this exact fibre.  One representative is never sufficient.

## 4. Outcome routing

Keep the B3-gentle and proper-B4 statements separate:

- no gentle lift in the complete row-36 fibre, producer/checker agreement, and
  `CLAIM-COVER-RUNG-1` -> `RUNG_FALL_CANDIDATE` (commander adjudicates DICHOT);
- a checked gentle lift -> `B3_SURVIVES_IN_NAMED_K` for that isolated refinement;
- gentle lifts exist but every one has nontrivial `Dpap` ->
  `PENT_WINDOW_REJECTS_FIXED_SEED` only; this is not gentle-fake and does not close
  the 648 B3 dichotomy;
- at least one lift has `Dpap=1` -> `PENT_SURVIVES_IN_NAMED_WINDOW`, not genuine.

The 159m ladder remains `PROVISIONAL_UNFROZEN` until the corrected quotient,
isolation, and both canaries are independently cross-checked.  Do not mutate or
resume dovetail v7.  A future interleaved campaign must use a fresh lineage.

## 5. Mandatory destructive controls

At minimum reject: original exponent-2 W2 relabelled as class 3; reversed (2.20)
order; LHS/RHS inversion mismatch; one deletion omitted; strand renumbering shift;
one coface swapped; identity-only canary; single representative reported as a fibre;
duplicate/omitted fibre row; non-isolated refinement; target row 35/37 substitution;
charming without onto; and producer receipt/hash mutation.

End the report with exact bytes/SHA-256 values, commands/runtimes, producer/checker
firewall statement, whether any GAP/GHA was used, the first missing datum, and one
of these scoped terminal tokens:

```text
CORRECTED_PENT_CANARIES_CROSS_CHECKED__INTERLEAVE_READY
CORRECTED_PENT_CANARY_CLASS3_WINDOW_BLIND
CORRECTED_PENT_CANARIES_UNKNOWN_ENV_OR_RESOURCE_BLOCKED
CORRECTED_PENT_CANARIES_FAIL_CLOSED_CONTRACT_MISMATCH
```
