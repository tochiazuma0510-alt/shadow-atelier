# Luna Task 541 — persist/replay the PSL504 MEMBER and materialise its Q0 residual

Role: Luna implementation/computation only.  Process every numbered section.
Do not change any file outside the five designated outputs below.  Do not
commit, push, dispatch GHA, use es7ops, or run more than one local Python
process at once.  This is a bounded payload repair, not a new search.

## 1. Audited premise and frozen capture

Read in full:

1. `sol/sol_reply_539_audit_r07_a0_psl504_member_v1.md`
2. `sol/fable_reply_r07_a0_paper_closure_v2_addendum.md`, especially 4.2--4.5
3. `search/d972_r07_a0_psl504_occurrence_floor_v1.py`
4. `search/check_d972_r07_a0_psl504_occurrence_floor_v1.py`

The already-audited producer JSON is outside the repository at

`C:\Users\81905\AppData\Local\Temp\task539_psl504_producer_stdout.json`

and must first match exactly:

```text
bytes  3,799,820
sha256 0f5dba1c51e5a39c46fa8a4382e6ee084fc8d629666114fb40000c54c5c91bb2
terminal PSL504_FLOOR_MEMBER
```

Do not rerun the four-minute closure unless this exact capture is missing or
fails its pin.  If it is missing, run the v1 producer once, sequentially,
capture its JSON, and require the same core fields before continuing.

## 2. Versioned producer/flattening tool

Create

`search/d972_r07_a0_psl504_member_payload_lift_v2.py`.

It must ingest the captured v1 JSON, validate all Task539 core counts, pin the
Task537 reply by exact SHA-256
`b331fea766aef5287f52dad25b01b70711b658c54294b5217afe2e1c0d79d002`
and exact verdict `PSL504_FLOOR_SOUND_AFTER_N_SPLIT_REPAIR`, and reject every
downstream positive flag.

Compose, over F3, in this order:

1. `member_coefficients` through `image_expressions` to coefficients of the
   505 retained occurrence-basis nodes;
2. each `basis_expressions` node recursively through `seed` leaves and
   `action(parent,letter)` edges;
3. actor paths into canonical literal terms
   `(seed_index, conjugator_word_in_x_y, coefficient)`.

Determine the correct prepend/append convention by an executable identity:
for every retained term, the six-tag PSL504 row obtained by applying the DAG
actors must equal the row of the literal conjugate
`d r_i d^-1`.  Do not infer this convention from naming alone.  Combine equal
literal terms mod 3 and discard zeros.  Preserve enough DAG data only if it
is needed for compactness; the certificate must in all cases contain a
canonical replayable literal-term representation.

Create the canonical certificate

`search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json`.

It must include frozen input hashes, core ranks/counts, the canonical literal
terms, their digest and size/maximum word length, and false flags for A0,
COMMON, compatible lift, fake, Ihara and verified.  It may call the object a
`PSL504 correction`; it must not call it a full A0 correction.

## 3. Q0 lift and order-2916 residual

Using the literal terms, not a fresh 1,469,664-state closure, replay the same
six occurrence formulas with the full pinned degree-36 Q0 permutations.
Compute sparsely:

```text
T_res = T_Q0 - A_g^Q0(z0)
```

with the sign convention independently fixed by projection to the already
solved PSL504 equation.  Check all of the following:

1. every compact seed and every literal conjugate evaluates to the identity
   in Q0;
2. its normalised exponent pair is `(0,0)` mod 3;
3. projection of every nonzero term of `T_res` to the first 9-point action
   cancels, equivalently `rho_*(T_res)=0` exactly;
4. recomputing the PSL504 aggregate from the literal terms equals the target;
5. the full Q0 sparse residual is canonical under a sorted coordinate
   encoding.

Do not enumerate Q0 or persist a huge coordinate body.  Put only the exact
support count, canonical SHA-256 digest, coordinate-value distribution, and
the deterministic reconstruction recipe/pins in the certificate.  This is
the explicit order-2916 residual *problem* of Fable v2 (4.2), not a proof that
the residual vanishes.

## 4. Independent checker

Create

`search/check_d972_r07_a0_psl504_member_payload_lift_v2.py`.

It must not import the producer or a new shared helper.  From the certificate
and frozen word/group inputs it must independently rebuild group operations,
the six substitutions, actor transport, PB3 normal map, target, literal
conjugates, PSL504 aggregate and full-Q0 residual.  It must reproduce the
literal-term digest, PSL target equality, residual support/digest and
`rho_*(T_res)=0`.

Also derive/check the two PB3 relation-boundary normal-map identities that
justify the hard-coded `(e_b,e_c,e_zaug)` quotient.  Use algebra/equivariance;
do not add a pointless 504-translate scan if the base identities imply it.

Run a small in-memory mutation suite that must reject at least: one literal
coefficient, one actor/conjugator letter, one frozen hash, the residual
digest, the terminal, and one downstream flag.  No long SELFTEST and no
second full closure.

## 5. Receipt and bounded execution

Create

`sol/luna_reply_541_r07_a0_psl504_member_payload_lift_v1.md`.

Report exact commands, wall times, peak RSS if easy to obtain, all output
sizes/SHA-256 values, number of literal terms, maximum conjugator length,
PSL504 replay result, Q0 residual support/digest, projection-to-PSL result,
PB3 gate and mutation result.  Distinguish `candidate` (producer) from
`cross-checked` (independent checker).  State explicitly:

```text
PSL504 MEMBER: [status]
LITERAL PSL504 CORRECTION PAYLOAD: [status]
Q0 ORDER-2916 RESIDUAL MATERIALISED: [status]
FULL Q0 COARSE MEMBER/NONMEMBER: NOT DECIDED
A0/COMMON/COMPATIBLE LIFT/FAKE/IHARA: NOT DECLARED
verified=false
```

## 6. Designated outputs only

1. `search/d972_r07_a0_psl504_member_payload_lift_v2.py`
2. `search/check_d972_r07_a0_psl504_member_payload_lift_v2.py`
3. `search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json`
4. `sol/luna_reply_541_r07_a0_psl504_member_payload_lift_v1.md`
5. Only if the pinned Task539 capture is absent:
   `%TEMP%\task541_psl504_producer_stdout.json` (outside repo; report hash)

On any semantic mismatch, stop with `UNKNOWN_SEMANTIC` and preserve all
downstream false flags.  Do not broaden the task into the C2^2 search.
