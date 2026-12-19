# Luna reply 320 - task307 v10 action-shape, pin, and echelon repair

Created exactly the five authorized v10 paths. No existing v7-v9 or other
repository path was edited. No Python, Node, GAP, GHA, workflow, git, or
network command was run. SELFTEST and PRODUCTION are UNEXECUTED; no
SELFTEST PASS or production result is claimed.

## Final identities

| path | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_joint_slice_kernel_general_v10.py` | 15310 | `54e9264ab6d1771970493c766b10601e848ec6fd432eae7f9d4e1a938753ead8` |
| `crosscheck/check_d972_r07_joint_slice_kernel_general_v10.py` | 28812 | `e186e3ec67adbb8199f78fd15f09eaa36c3e28c2954d39c3bce80648b811b739` |
| `search/d972_r07_joint_slice_kernel_general_gha_driver_v10.g` | 6417 | `6ffe5fe493627fb096387d0ac42a6f22da0351d747d52ba2997789fcd7833a1e` |
| `search/certs/d972_r07_joint_slice_kernel_general_selftest_v10_20260828.json` | 10356 | `645eac3beb37c65803d44bdd3661ddb77f757182fe257cb5809db562bc8240e9` |
| `sol/luna_reply_320_r07_task307_v10_action_shape_pin_echelon_repair.md` | 8590 | [self-hash intentionally omitted] |

All five new text files have exactly one final LF and no CR bytes. The driver
is ASCII-only. Its three input pins are the exact producer, checker, and
fixture identities in the table, including the full 64-hex fixture digest.

## Exact twelve fixture edits

The 30 repaired base/binding pairs and all five expected objects were retained.
Only the following trailing scalar zeros were appended to m.eta_matrix. Every
listed old row is length 10; every new row is length 11.

| case | zero-based rows | old row -> new row |
|---|---|---|
| nonzero-member | 6 | [0,0,0,0,0,0,1,0,0,0] -> [0,0,0,0,0,0,1,0,0,0,0] |
| nonzero-member | 7 | [0,0,0,0,0,0,0,1,0,0] -> [0,0,0,0,0,0,0,1,0,0,0] |
| outside-nonmember | 6 | [0,0,0,0,0,0,1,0,0,0] -> [0,0,0,0,0,0,1,0,0,0,0] |
| outside-nonmember | 7 | [0,0,0,0,0,0,0,1,0,0] -> [0,0,0,0,0,0,0,1,0,0,0] |
| zero-member | 6 | [0,0,0,0,0,0,1,0,0,0] -> [0,0,0,0,0,0,1,0,0,0,0] |
| zero-member | 7 | [0,0,0,0,0,0,0,1,0,0] -> [0,0,0,0,0,0,0,1,0,0,0] |
| zero-nonmember | 4 | [0,0,0,0,1,0,0,0,0,0] -> [0,0,0,0,1,0,0,0,0,0,0] |
| zero-nonmember | 5 | [0,0,0,0,0,1,0,0,0,0] -> [0,0,0,0,0,1,0,0,0,0,0] |
| zero-nonmember | 6 | [0,0,0,0,0,0,1,0,0,0] -> [0,0,0,0,0,0,1,0,0,0,0] |
| zero-nonmember | 7 | [0,0,0,0,0,0,0,1,0,0] -> [0,0,0,0,0,0,0,1,0,0,0] |
| post-c-cancel | 6 | [0,0,0,0,0,0,1,0,0,0] -> [0,0,0,0,0,0,1,0,0,0,0] |
| post-c-cancel | 7 | [0,0,0,0,0,0,0,1,0,0] -> [0,0,0,0,0,0,0,1,0,0,0] |

No nontrailing entry, target, expected tuple, case/action order, mutation
owner, or terminal was changed. The five expected tuples remain:

```
nonzero-member       2 2 8 2 MEMBER
outside-nonmember    1 1 2 1 NONMEMBER
zero-member          1 1 2 0 MEMBER
zero-nonmember       1 0 0 0 NONMEMBER
post-c-cancel        2 1 2 1 MEMBER
```

## Full literal action-shape table

The producer and checker each preflight all five cases and all six stored
actions before compile, replay, or mutation. The preflight uses fixed
dimensions, checks every row length, requires exact int scalars in F3, and
does not infer action shape from base matrices. The old ragged eta rows are
therefore rejected before any case operation.

| case / stored action | theta rows; lengths | z rows; lengths | eta rows; lengths |
|---|---|---|---|
| nonzero-member / m | 2; 2,2 | 2; 2,2 | 11; 11,11,11,11,11,11,11,11,11,11,11 |
| nonzero-member / n | 2; 2,2 | 2; 2,2 | 11; 11,11,11,11,11,11,11,11,11,11,11 |
| outside-nonmember / m | 2; 2,2 | 2; 2,2 | 11; 11,11,11,11,11,11,11,11,11,11,11 |
| zero-member / m | 2; 2,2 | 2; 2,2 | 11; 11,11,11,11,11,11,11,11,11,11,11 |
| zero-nonmember / m | 2; 2,2 | 2; 2,2 | 11; 11,11,11,11,11,11,11,11,11,11,11 |
| post-c-cancel / m | 2; 2,2 | 2; 2,2 | 11; 11,11,11,11,11,11,11,11,11,11,11 |

The base preflight retains the exact five-by-six pair list:
A_theta, A_Z, A_E, D, O, and C against their binding fields. Their fixed
dimensions are respectively 2x2, 2x2, 11x11, 2x2, 11x2, and 1x11, with
literal equality checked for both sides in every case. Thus all 30 pairs pass
the static literal fixture gate.

| case | A_theta / binding | A_Z / binding | A_E / binding | D / binding | O / binding | C / binding |
|---|---|---|---|---|---|---|
| nonzero-member | 2 rows (2,2) equal | 2 rows (2,2) equal | 11 rows (11,11,11,11,11,11,11,11,11,11,11) equal | 2 rows (2,2) equal | 11 rows (2,2,2,2,2,2,2,2,2,2,2) equal | 1 row (11) equal |
| outside-nonmember | 2 rows (2,2) equal | 2 rows (2,2) equal | 11 rows (11,11,11,11,11,11,11,11,11,11,11) equal | 2 rows (2,2) equal | 11 rows (2,2,2,2,2,2,2,2,2,2,2) equal | 1 row (11) equal |
| zero-member | 2 rows (2,2) equal | 2 rows (2,2) equal | 11 rows (11,11,11,11,11,11,11,11,11,11,11) equal | 2 rows (2,2) equal | 11 rows (2,2,2,2,2,2,2,2,2,2,2) equal | 1 row (11) equal |
| zero-nonmember | 2 rows (2,2) equal | 2 rows (2,2) equal | 11 rows (11,11,11,11,11,11,11,11,11,11,11) equal | 2 rows (2,2) equal | 11 rows (2,2,2,2,2,2,2,2,2,2,2) equal | 1 row (11) equal |
| post-c-cancel | 2 rows (2,2) equal | 2 rows (2,2) equal | 11 rows (11,11,11,11,11,11,11,11,11,11,11) equal | 2 rows (2,2) equal | 11 rows (2,2,2,2,2,2,2,2,2,2,2) equal | 1 row (11) equal |

## Incremental echelon repair

The producer now owns a live F3Echelon with normalized pivot rows. Each
closure candidate is reduced and inserted once; a stored closure row is
already independent. A queued-flat set preserves seed precedence and
lexicographic action order without a rank rebuild. The finite baseline queue
pop counts are 4, 1, 1, 1, and 2 for the five cases; accepted closure ranks
are 2, 1, 1, 1, and 2. The queue bound is
seed_count + theta_dimension * action_count (at most 6).

The checker independently owns an IndependentBasis with its own reduction,
insertion, containment, and coordinate/change-of-basis method. Its reverse
action replay uses the same finite queue bound but does not import producer
code. Receipt span checks use incremental bases. The duplicate first-row
containment check is removed; full two-way span and ancestry checks remain.
Independent left-kernel enumeration, exact Hd1 reconstruction, MEMBER
equations/ancestry, and NONMEMBER dual equations remain.

The concrete avoidable base-echelon rebuild accounting from the v9 audit is:

| closure owner | v9 avoidable rebuilds | v10 avoidable rebuilds |
|---|---:|---:|
| producer | 13 (4 pre-pop + 9 per-action) | 0 |
| checker | 18 (9 per-pop + 9 per-action) | 0 |
| total | 31 | 0 |

No 3^11 enumeration, retry, process pool, background subprocess, sleep,
polling, lock, or new unbounded loop was introduced.

## Mutation and driver reachability

The complete 19-owner roster is retained, in order:

```
field_modulus, theta_seed, theta_action, z_action, eta_action,
D_entry, O_entry, C_entry, action_order, premature_C, target,
seed_index, parent, row_theta, left_kernel, Hd1, member_ancestry,
dual, terminal
```

After the literal repair, static reachability is present for all five
baseline cases, the producer wrong-seal canary, all 19 producer mutations,
the checker wrong-seal canary, and all 19 checker semantic mutations. Every
mutation has a canonical change, reseal, and semantic rejection oracle; no
mere reseal or no-op is counted. The checker routes the 11 fixture owners to
independent_terminal and the 8 receipt owners to replay. Actual counts remain
0/19 and 0/19 because no program was executed.

The ASCII v10 driver rejects any stale v7, v8, v9, or v10 output artifact,
pins all three inputs above, invokes the v10 producer once and then the v10
checker once, requires exact-one full-line SELFTEST/PRODUCTION terminals and
terminal equality, and writes the sole v10 sentinel only after all gates.
Production remains exactly
`STATIC_BLOCKED:actual typed matrices are not staged`.

The reply byte length is 8590 without a self-referential hash.

TASK320/V10 ACTION-SHAPE/PIN/ECHELON REPAIR: COMPLETE
FIVE-CASE ACTION SHAPES:                  6/6 x (2x2,2x2,11x11) STATIC
FIVE-CASE BASE/BINDING PAIRS:             30/30 LITERAL EQUAL
FIXTURE ROW EDITS:                        12 TRAILING ZEROS
EXPECTED TUPLES CHANGED:                  NO
PRODUCER AVOIDABLE REBUILDS:              0 (target)
CHECKER AVOIDABLE REBUILDS:               0 (target)
PRODUCER MUTATIONS ACTUAL:                0/19
CHECKER MUTATIONS ACTUAL:                 0/19
EXECUTION:                                UNEXECUTED
ACTUAL A5 / ACTUAL A6:                    0/3 / 0/3
LIFT / FAKE / IHARA:                      NONE

TASK320_R07_TASK307_V10_ACTION_SHAPE_PIN_ECHELON_REPAIR_COMMISSION
