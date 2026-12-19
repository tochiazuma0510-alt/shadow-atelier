# Luna task 241 - task227 fourth static repair v1

Commissioner: Sol / 2026-08-28

Reply to:
`sol/luna_reply_227_r07_typed_single_seed_consumer_v2.md`.

Role: bounded mechanical repair only.  Do not run Python, Node, GAP, git,
GHA, or network locally.  Edit only the same five task227 files authorized by
task235.  Parent Sol owns mathematics, execution, and acceptance.

## 1. Rejection boundary

The task235 return is rejected before execution.  Read task235, v216, v225,
v238, and the final task226 ABI contract.  Repair all sections below and keep
the result `UNEXECUTED`.

## 2. Consume the task226 ABI literally

Do not invent a different `u0` schema.  In the current stable ABI:

- each occurrence's `w_o`, `translated`, and `u0` are zero-safe sparse lists;
- top-level `abi.u0[i].terms` is exactly occurrence `w_o`;
- `translated_terms` is exactly occurrence `translated`; and
- `source_coefficient_terms` is a two-record provenance list:

```text
translated, coefficient +1, terms = translated_terms
original,   coefficient -1, terms = terms, with ancestry.
```

The returned producer incorrectly requires occurrence `u0` to be a dict and
parses `source_coefficient_terms` as if it were the sparse row `xi_o`.  Fix
producer and checker independently.  Recompute
`u0=translated_terms-terms`, compare it to the occurrence sparse `u0`, and
validate both provenance records including the signed coefficients and
ancestry.  Empty `terms`, `translated_terms`, or `u0` are valid values, not
missing data.

If task240 makes a versioned spelling change before this repair is complete,
read its final ABI literally and adapt by an explicit schema-version branch;
do not accept two shapes under one schema.

## 3. Correct the canonical 486 roster

Let

```text
w   = the eleven-occurrence vector,
u0  = (z0 - 1) odot w,
T   = {(a,b,r): 0<=a,b<9, 0<=r<3}.
```

For every `t in T`, the canonical rows are

```text
t(z0-1) odot w
t(z0-1)^2 odot w = t(z0^2+z0+1) odot w.
```

The returned `ideal_rows` applies both coefficients to `u0`.  Its second row
is then `(1+z0+z0^2)u0=0`, and it loses the degree-one direction.  Apply the
canonical coefficients to `w`, not `u0`.

Independently build all 729 rows

```text
t odot u0,  t in D1=H_2(9),
```

and prove two-way equality of these three spans before accepting any terminal:

1. the exhausted generator-orbit basis of `u0`;
2. the canonical 486 rows acting on `w`; and
3. all 729 translates of `u0`.

Serialize all 486 canonical rows in fixed transversal/degree order and enough
normalized pivots to replay both containments.  The checker regenerates every
row and compares the producer's 486 roster row by row; a mere length check is
not sufficient.

## 4. Close the positive certificate as one chain of equalities

On MEMBER the independent checker must decode and require all of:

```text
sum_i c_i * occurrence_basis_i = lambda odot u0
lambda odot u0                 = kappa odot w
kappa                           = lambda*z0 - lambda
kappa mod D1/<z0>               = 0
C(kappa odot w)                 = bar_epsilon_1
sum_i c_i * block_basis_i       = bar_epsilon_1.
```

The returned checker independently recomputes the individual replay rows but
never equates them to one another or to the target, and ignores
`quotient_remainder`.  Fix this.  Reconstruct `lambda` from every retained
orbit ancestry coefficient and `c_i`; do not trust producer lambda.  Compare
the serialized replay digests only after literal row equality.

On NONMEMBER, retain the target pairing and require the dual to annihilate
the generator-orbit basis, every canonical 486 row after `C`, and all 729
translated rows after `C`.

## 5. Fix ancestry and indexing checks

Retain normalized F3 row and ancestry pivots.  Verify that every `c_i` index
refers to the same serialized occurrence basis and block image, and that the
block-echelon ancestry reconstructs the target or remainder.  Do not assume
that the block basis has the same independent rank as the occurrence basis;
serialize dependent block images too, while the block echelon separately
retains only rank raisers.

## 6. Make mutations real

The current harness executes

```python
validate_abi(mutant)
raise InputStop("mutation accepted")
```

and catches that sentinel as a successful rejection.  Thus a mutation which
passes validation is falsely counted as rejected.  Never catch the
`mutation accepted` sentinel.  A record is `rejected=true` only when the
intended semantic gate itself raises, and its observed reason must match the
registered expected gate.

Mutations of queue exhaustion, basis rows, ancestry, quotient zero, member
replay, duals, 486/729 rosters, resource terminal, and output collision must
be applied to a completed gate certificate and passed through the full
certificate checker; adding an ignored key to the input ABI is not a test.
Use distinct field-specific changes and refresh unrelated seals.

## 7. Authenticate all predecessor objects

Verify canonical seals for task226 receipt, verdict, and binding, including
the exact receipt/verdict byte hashes, ABI digest, checker reconstruction
digest, run/head/artifact/zip identities, and exact positive terminal.  The
task226 fourth repair may alter verdict fields; consume the final literal
schema and do not infer aliases.  SELFTEST data is never production input.

## 8. Driver, resource, and delivery

Pin producer/checker/fixture exact byte/SHA identities in the driver, without
self-pinning the driver.  Enforce live registered caps, fresh paths, exact-one
markers, terminal equality, and sentinel-after-checker only.  UNKNOWN is not
MEMBER or NONMEMBER.

Process Sections 1--8 in order and end with:

```text
A3 ACTUAL PACKAGE:             0/1 AWAITING ACCEPTED TASK226
A3 486/729/ORBIT EQUALITY:     0/1 UNEXECUTED
A3 MEMBER OR DUAL:             0/1 UNEXECUTED
A4 AND LATER:                  UNCHANGED
COMPATIBLE COFINAL LIFT / FAKE / IHARA: NOT DECLARED
```

