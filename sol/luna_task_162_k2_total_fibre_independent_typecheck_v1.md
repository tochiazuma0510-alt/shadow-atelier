# Luna task 162: independent K2 total-fibre and type audit v1

Role: Luna (mechanical implementation and finite computation only).
Date: 2026-08-25.

## 1. Question to adjudicate

An existing producer candidate, GHA run `32813540433`, reports for the
putative reduction

```text
GT_3(K2) -> X, |X|=972
```

that all `972*48=46656` raw points were visited, `216` passed, and the
roof-support histogram was `{0:864, 2:108}`.  Rows 9 and 36 each had two
passing lifts.  The passing-roster digest was

```text
ec05b33f9121caa46d8944be84a20ee03088dccd596dc9d6baf36a8bdbc64f76
```

and the full raw digest was

```text
e99c10b9963014a873c7e82a29bc30dfc7f1fed0a3ce91a6268163d2d59f4684
```

This conflicts prima facie with the separately recorded arithmetic subgroup
of order 324 if both statements concern the same typed roof and the same
isolated quotient.  Determine whether the 216/108 result is reproducible and
whether those objects are actually identical.

## 2. Independence firewall

Build a new checker from the frozen mathematical definitions and primitive
certificates.  Do **not** import, execute, copy helper functions from, or use
as an oracle any of

```text
search/d972_k2_total_fibre_roster_producer_v1.py
search/d972_k2_total_fibre_roster_producer_v2.py
search/d972_k2_total_fibre_roster_producer_v3.py
```

The observed counts and digests in Section 1 may appear only as expected
constants checked after the independent roster has been constructed.  List
every mathematical input and its byte/SHA256 pin.  Reconstruct group laws,
generators, reduction, GT predicates, and enumeration independently.  If a
primitive certificate itself embeds a derived helper table, cross-check that
table from a second representation before using it.

## 3. Mandatory type audit

Identify, with explicit maps and generator images:

1. the exact 972-element object called `X` by the K2 computation;
2. the exact 972-element object containing the alleged arithmetic subgroup
   `A` of order 324;
3. whether the two enumerations use the same zero-based row keys;
4. whether the K2 quotient is isolated from the roof quotient in the sense
   required for arithmetic elements to lift;
5. the modulus-9 generator convention, especially the competing encodings
   `y=(+1,1)` and `y=(-1,1)`;
6. the precise coordinate conjugacy/automorphism, if any, transporting one
   convention to the other, and whether it commutes with K2 reduction;
7. whether rows 9 and 36 in the K2 checker are literally the already pinned
   rows 9 and 36, rather than merely isomorphic relabelings.

Give a commutative-square PASS/FAIL for every claimed identification.  If
one square fails, report the first concrete counterexample and stop any
mathematical promotion.

## 4. Independent exhaustive checker

Subject to the type audit, enumerate the complete 46,656-point raw fibre and
independently evaluate every literal gate.  Report at least:

- raw and valid totals;
- complete rejection-reason histogram with an explicit precedence rule;
- per-roof valid-count histogram;
- row 9 and row 36 rosters;
- independently serialized raw and passing-roster SHA256 digests;
- coverage and uniqueness assertions;
- destructive mutants for reduction, word convention, charming commutator,
  and h11/pentagon gates.

The checker must fail closed.  A mismatch is a first-class result, not an
error to repair by adapting conventions after seeing the target count.

## 5. Arithmetic 324 versus support 108 adjudication

Do not infer a contradiction from cardinalities alone.  Reconstruct or replay
the order-324 subgroup in its own frozen type, transport it through the maps
proved in Section 3, and test its 324 elements against the independently
computed roof support.  Return exactly one of:

```text
SAME_TYPE_CONTRADICTION
TYPE_MISMATCH_EXPLAINED
PRODUCER_RESULT_REFUTED
ARITHMETIC_324_PREMISE_NOT_AUTHENTICATED
BLOCKED_WITH_EXPLICIT_MISSING_INPUT
```

For `SAME_TYPE_CONTRADICTION`, name the earliest theorem/premise that cannot
coexist with the finite table; do not decide which theorem is false without
an independent proof.  For `TYPE_MISMATCH_EXPLAINED`, give the exact failed
map and correction.

## 6. Deliverables and execution policy

Create only versioned files needed for this task, preferably

```text
crosscheck/check_d972_k2_total_fibre_independent_v1.py
search/d972_k2_total_fibre_independent_gha_v1.g
sol/luna_reply_162_k2_total_fibre_independent_typecheck_v1.md
```

Temporary files go outside the repository.  Run only AST/parse, self-tests,
and small destructive controls locally.  Do not run the full 46,656-point
job locally if it is heavy.  Do not use git, credentials, or GHA; the parent
Sol session is the broker and will dispatch after reviewing the assets.

The report must distinguish `candidate`, `cross_checked`, and `verified` in
the repository sense.  No result is `verified` without Lean.

