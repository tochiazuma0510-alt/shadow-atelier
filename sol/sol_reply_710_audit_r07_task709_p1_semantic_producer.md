# Sol(max) Task710: Task709 componentwise P1 semantic-producer audit

## Verdict

`FAIL_P1_SEMANTIC_PRODUCER`

`SAFE_TO_DISPATCH_GHA=no`

`verified=false`

The phase-separated v482 design remains mathematically and computationally
sound, and no redesign or resident global matrix is needed.  The frozen v1
candidate is not executable as a production replay, however: six of the
seven reported hazards are real, one additional root-API failure stops both
artifact phases before arithmetic, the receipt join can certify malformed
inputs, and the mandatory selftest does not reach the affected live phase
paths.  All required repairs are finite and local.

No actual Task554 artifact was opened or replayed.  I performed no GHA,
production, git, implementation, or unrelated audit action.

## Exact audited receipts

| path | bytes | LF count | final LF | SHA-256 |
|---|---:|---:|---|---|
| `search/d972_r07_grade2_p1_componentwise_semantic_replay_v1.py` | `21571` | `190` | yes | `c4574c4fd512a38c3c2a1b7a1e0abff126233c2eb07d5d26797ef8493db81e55` |
| `sol/luna_task_709_r07_p1_componentwise_semantic_producer.md` | `5849` | `53` | yes | `cd32d262766855f3d517d93e460db001d1dd2c6416312d75fb4b95b93ef1e3d9` |
| `sol/luna_reply_709_r07_p1_componentwise_semantic_producer.md` | `2880` | `70` | yes | `71864b7799e425d0bc91b3a1d9f6bed6a3be3b3200fde101d0d03523f4fd88e9` |
| `sol/proof_r07_grade2_p1_componentwise_semantic_replay_v482.md` | `7343` | `162` | yes | `f8a8684544bcc125c075b59ff793041906aa9bb53cfff0d223166a4894597a92` |
| `sol/sol_reply_706_audit_r07_v482_componentwise_semantics.md` | `7563` | `167` | yes | `220c019516da0bd7ee2fe4f6634bf448a581c451fab9c921c6b0b40ebafc13f3` |
| `search/d972_r07_a0_first_rung_grade1_v4.py` | `144552` | `3326` | yes | `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4` |
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | `47995` | `545` | yes | `38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73` |
| `sol/sol_task_710_audit_r07_task709_p1_semantic_producer.txt` | `2393` | `11` | yes | `af0d1bc304a34d5e7d2df5d7c555f5d6ee22e19ebf82e2b2796dcdb3b0431814` |

The candidate exactly matches the claimed 21,571-byte / 190-LF / SHA-256
receipt, and both dynamically loaded source pins match their actual files.

## Bounded execution and phase reachability

Permitted checks gave:

```text
py_compile                                      PASS
--selftest                                      PASS (12 reported rejections)
load_v4, CLI-equivalent search/ sys.path        PASS
load_structural                                 PASS
exact_root(valid temporary directory)           AttributeError:
  'os.stat_result' object has no attribute 'is_dir'
block_envelope(stub of exact 3-value API)        ValueError:
  too many values to unpack (expected 2)
join(five canonical, mathematically correct receipts)
  REJECT join_obligation_counts; computed LHS=67178
join(canonical but malformed/compensated receipts)
  ACCEPT TASK554_P1_COMPONENTWISE_SEMANTICS_REPLAYED
```

The selftest result is therefore not evidence that any complete production
phase works.  CLI tracing is:

- prepare: `main:185 -> replay_prepare:92 -> authenticated_prepare:83`;
  the added `exact_root` defect is reached before the first occurrence
  arithmetic at `:95`;
- block: `main:186 -> replay_block:130 -> authenticated_prepare:83`, so the
  same root defect occurs before packet insertion; after that repair the
  envelope unpack defect occurs at `:129-131`, and after that the actor-row
  defect occurs at `:141-143`;
- join: `main:187 -> join:154`; correctly counted receipts reach and fail the
  equation at `:157`.

## Adjudication of the seven reported hazards

### A. Packet origin offsets: blocker

For every old character, `replay_prepare` opens each of the four packet files
afresh at byte zero (`:98-106`) and immediately consumes that character's 44
seed rows followed by `4*r_chi` actor rows (`:108-121`).  The authenticated
origin ranges are

```text
chi 0  [0,2064)
chi 1  [2064,4120)
chi 2  [4120,6176)
chi 3  [6176,8232)
```

but the current reads are `[0,2064)`, then `[0,2056)` three times.  Thus only
the first character addresses the intended packet origins.  Whole-file SHA
authentication in `exact_packet_stream` does not repair the semantic index.
The current phase cannot establish all 32,928 direct-residual-to-packet
halves.

Minimal repair: authenticate the four packet paths once outside the character
loop; for character `ci`, take the already authenticated
`body['old_blocks'][ci]['defect_origin_range']`, seek every packet stream to
`begin*(SOURCE_BLOCK_WIDTH//4)`, consume exactly `end-begin` rows, and assert
the resulting byte position (plus EOF at the final range).  This also removes
the current sixteen repeated full packet-authentication passes.  Keep the
current negative old-lift subtraction and component order unchanged.

### B. Structural envelope return shape: blocker

The pinned, Task705-accepted structural helper returns
`(safe_root, body, serialized_body_bytes)`.  `block_envelope` unpacks it as
two values at `:129`, so every block replay raises before block arithmetic.

Minimal repair: unpack all three values, retain the returned safe root, and
use that root for the final basis read; return only the values the caller
actually needs.  Do not copy or bypass the accepted envelope validator.

### C. Actor transition row: blocker

At `:141-143`, `row=[]` is followed by `row[ai]=expression`.  The first actor
therefore raises `IndexError`.  Minimal repair: initialize exactly four
slots (`[None]*4`) or append in the fixed `ACTORS` order, require all four
filled, and then assign `transitions[pivot]`.

### D. Dynamic-module registration: not a blocker for these frozen modules

`load_module` does not register its temporary name in `sys.modules`
(`:32-37`).  Nevertheless, both exact pinned modules load successfully under
the same `search/` import path supplied by direct CLI execution.  They use no
dataclass, pickling, recursive self-import, or other registration-dependent
facility.  A direct CLI smoke reached the deliberately missing test root
after loading v4.  Thus adding `sys.modules[name]=mod` is optional here and is
not a Task710 release repair.

### E. Projector assertion: blocker

`assert_projector_identity` pins the four words and checks only the PSL
component of their endpoints, then proves merely `4 mod 3 = 1` by counting
characters (`:68-73`).  It never evaluates a character coefficient.  The
required Walsh sums in the registered parity order are

```text
[sum_chi chi(a)]_(a=(00,01,10,11)) mod 3 = [1,0,0,0].
```

A bounded calculation with the pinned `v4.cv` reproduced exactly that
vector, while the current helper contains no call to `cv`.

Minimal repair: check each word's complete Q1 endpoint/parity and explicitly
compute all four field sums with `v4.cv`, requiring `[1,0,0,0]`; include that
vector/digest in the projector receipt.  The join must compare the received
projector receipt to this independently recomputed exact object, rather than
merely call the helper and ignore its return value.

### F. Compound-obligation equation: blocker

The four valid block receipts contribute

```text
sum_lambda (8232 + 4*n_lambda) = 57108.
```

The old lower families contribute `176+8056=8232`, hence
`57108+8232=65340`.  The join instead adds `2014+8056`, producing 67,178
(`:157`).  Therefore correct receipts deterministically fail.

Minimal repair: add the exact receipt fields
`prepare.counts.old_seed_lower + prepare.counts.old_actor_lower`, not
`old_ranks + old_actor_lower`, to the block compound sum.

### G. Nested receipt validation: blocker

`exact_receipt` checks only canonical top-level keys and the self producer
hash (`:151-152`).  The join then checks a few equalities and aggregate sums
(`:155-157`).  It does not enforce the frozen source ancestry on the prepare
receipt, the prepare receipt's own body ancestry, nested exact key/type sets,
per-index ranks/attempts/counts, its input-manifest pin, projector receipt,
equality-receipt digest, outer false flags, or exact boolean false values in
`downstream_claim_flags`.

This is exploitable without a hash collision.  A bounded canonical five-file
smoke used common but wrong run/attempt/head, a wrong prepare body and input
manifest, altered projector/equality/DAG digests, integer-zero claim values,
true outer claims, `rank=False`, wrong remaining per-block ranks, arbitrary
`attempts=True`, and an extra nested count key.  By compensating only the
unchecked aggregate compound counts, the frozen `join` emitted
`TASK554_P1_COMPONENTWISE_SEMANTICS_REPLAYED`.

Minimal repair is one shared exact receipt validator, used by the production
join, which requires:

1. exact schemas/phases/current producer, fixed
   `SOURCE_RUN/SOURCE_ATTEMPT/SOURCE_HEAD`, `PREPARE_DIGEST`, recomputed pinned
   input-manifest digest, and indexed `PARENTS/BASIS` ancestry;
2. exact nested key sets and plain integer (never bool) counts, indices,
   ranks and attempts, with ranks `(1509,1512,1512,1512)`, attempts
   `(14268,14280,14280,14280)`, and each block's exact count equations;
3. the four-entry equality-receipt structure/order and
   `equality_receipts_sha256 == SHA256(canonical(equality_receipts))`, plus
   the exact recomputed projector object;
4. exact digest syntax and every nested and outer downstream claim as the
   boolean singleton `False`; elapsed/RSS fields must also reject bool aliases.

## Additional blocker: valid roots always raise

`exact_root` assigns `root.lstat()` to `info` and calls `info.is_dir()`
(`:38-44`).  In Python 3.13 that value is an `os.stat_result`, which has no
such method.  The bounded valid-directory smoke reproduced the
`AttributeError`.  Both prepare and block modes call this helper through
`authenticated_prepare`, so neither can reach its arithmetic even with
perfect artifacts.

Minimal repair: use the lstat mode (`stat.S_ISDIR(info.st_mode)`) and the
same lstat-mode regular-file/no-link test for members.  Call this non-following
root gate before `read_sealed`, rather than reading HEAD/body before the
safety gate as currently ordered at `:84-85`.

## Additional contract blocker: the selftest bypasses the phases

The mandatory fixtures at `:163-180` never call `replay_prepare`,
`replay_block`, or `join`.  Most call only trivial comparison primitives;
the bool test calls `plain_int` even though the join never does.  Duplicate
and missing join tests call only `validate_join_indices`.  Most starkly,
`fixture_accept` is incremented by an `if False else 1` expression at `:165`,
so its supposed accepting helper call is not executed at all.  This explains
why the green selftest misses the offset, arity, row, projector, equation,
receipt, and root failures.

Minimal repair: factor only the existing prepare packet-segment arithmetic,
block insertion/FIFO arithmetic, projector gate, and exact join validator
into the production-called helpers, then send bounded toy roots/arrays and a
complete canonical five-receipt set through those same helpers.  Require a
real accepted fixture and the exact Task709 mutations, including a second
character packet-offset case, the three-value envelope API, actor slot fill,
correct-count join acceptance, and every charged nested receipt mutation.
No production-sized fixture is needed.

## Arithmetic, ordering, memory, and claim boundary

Apart from the blockers above, the arithmetic direction is correct.  The
prepare kernel regenerates each old lower closure and compares the complete
record and final lower bytes (`:98-105`), reconstructs old lifts in DAG order
and compares their packed bytes, and forms each packet candidate as direct
grade minus the stored old-lift coefficients before taking the four ordered
lambda components (`:108-119`).  There is no raw-grade/sign reversal.  With
the range repair, this is exactly the 176 old-seed lower, 8,056 old-actor
lower, 2,014 old-DAG, and 32,928 direct-packet obligations.

After the envelope and row repairs, the block kernel consumes all 8,232
packet rows in order, compares every insertion expression and accepted node,
uses FIFO `pop(0)` with the fixed actor order, checks strictly prior DAG
reductions, compares all stored transition expressions and the complete DAG
digest, and byte-compares the final packed owner to the authenticated basis
(`:132-150`).  It then establishes 8,232 packet-basis, `4*n_lambda` actor,
and `n_lambda` DAG identities per block.  Passing the already-packed packet
row directly to `PackedEchelon.insert` would avoid the current packed-to-dense-
to-packed round trip at `:135`, but this is not a separate correctness
blocker.

No `8059 x 96776` or other global dense matrix, cross-block resident family,
parallel worker, semantic shortcut, grade-two computation, independent
checker, A0, COMMON, compatible-lift, FAKE, IHARA, or verified claim was
found.  The allowed local widths are the v482 widths 6,056, 72,576 and
18,144.  Once the finite repairs and genuinely live fixtures pass a new
audit, the phase-separated producer remains the right design for the actual
GHA replay; actual semantic promotion and independent checking remain
pending.
