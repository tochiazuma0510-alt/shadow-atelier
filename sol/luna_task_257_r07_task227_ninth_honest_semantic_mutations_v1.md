# Luna task 257 — task227 ninth honest semantic-mutation repair v1

Role: bounded implementation repair only.  Read task248, task251, task255,
and the current five task227 files in full.  Do not run Python, Node, GAP,
git, GHA, or network.  Edit only the same five task227 files.

## Exact parent rejection after task255

Task255 correctly removed duplicate ancestry rows and the checker `all(bool)`.
The result is still guaranteed to fail SELFTEST and still violates task248
Section 4:

- `mutation_execution` mutates only the toy ABI and calls only
  `validate_abi`.
- `target_abi_binding` changes `bar_epsilon_1.H1`, which `validate_abi` does
  not parse; it therefore reaches uncaught `MutationAccepted`.  The later
  queue/orbit/member/dual mutations have the same defect and do not touch
  their advertised owners.
- `expected_gate` is filled from `str(exc)` and `observed_reason` is set to the
  same value.  This is tautological, not a preregistered expected gate.
- The independent checker merely checks those two producer strings for
  equality and does not run its own mutations.

No A3 GHA run is authorized for this return.

## Required repair — task248 Section 4 literally

1. Keep the exact 24-name roster, but map every name one-to-one to an extant
   owner in a production-shaped SELFTEST certificate.  ABI owners may mutate
   the embedded case ABI.  Closure owners must mutate the encoded case gate,
   not an unrelated target input.  At minimum use:

```text
task226_binding                  predecessor/ABI authentication owner
translated_provenance_keyset    translated provenance record
original_ancestry               original provenance ancestry object
w_abi_binding                   embedded ABI w_o / serialized exact w binding
u0_abi_binding                  embedded ABI u0 / serialized exact u0 binding
target_abi_binding              embedded ABI target / serialized target binding
noncentral_action_order         action-order canary or reconstructed action row
occurrence_basis_row            encoded occurrence_basis row
occurrence_ancestry             corresponding encoded ancestry row
queue_invariance                queue_exhausted / independently rebuilt orbit
orbit_vs_486                    one canonical ideal_486 row
orbit_vs_729                    one translate_729 row
premature_block_sum             block basis/echelon before target solve
member_lambda_u0                MEMBER lambda/replay row
member_kappa_w                  MEMBER kappa/replay row
member_target                   MEMBER final target/C replay
quotient_zero                   MEMBER quotient remainder
dual_orbit_annihilation         NONMEMBER dual versus rebuilt orbit
dual_486_annihilation           NONMEMBER dual versus ideal_486
dual_729_annihilation           NONMEMBER dual versus translate_729
dual_target_pairing             NONMEMBER dual versus target
terminal_vocabulary             envelope terminal
resource_terminal               resource receipt/cap owner
forbidden_conclusion            one forbidden conclusion flag
```

2. Add a complete producer-side validator for an encoded case.  It must
   independently decode/reconstruct the embedded ABI, exact w/u0/target,
   occurrence ancestry, queue/orbit span, canonical 486 rows, all 729
   translates, block map, and the relevant MEMBER chain or NONMEMBER dual
   conditions.  Reuse mathematical primitives but do not replace checks by
   booleans.
3. Define a fixed `EXPECTED_GATES` dictionary before mutation execution.
   Each mutation changes exactly one owner (and only unrelated seals needed to
   reach it), calls the complete validator, catches only `InputStop`, and
   requires `str(exc) == EXPECTED_GATES[name]`.  If validation returns, raise
   uncaught `MutationAccepted`.  `KeyError`, missing paths, and dynamic copying
   of the observed reason do not count.
4. The checker must implement and execute its own 24 mutations on the
   producer SELFTEST cases, using checker-side reconstruction/`verify_gate`
   and its own fixed expected-gate table.  Do not trust producer mutation
   evidence as the semantic test.  Require both exact rosters/gates and 24/24
   independent rejections.
5. Strengthen ABI validation to parse/canonicalize every target block and to
   restrict orientation to the actual task226 vocabulary, but do not use that
   strengthening to alias the orbit/member/dual owners back onto the same ABI
   field.
6. Preserve exact ancestry object, action `p*g*p^-1`, 486/729 six-way span,
   MEMBER/dual mathematics, terminal semantics, caps, and false downstream
   flags.  Refresh driver/fixture/reply pins.  Remain `UNEXECUTED`.

Report exact byte/SHA identities for all five files.  A3 remains 0/3 until an
actual accepted task226 package and production MEMBER/NONMEMBER exist.
