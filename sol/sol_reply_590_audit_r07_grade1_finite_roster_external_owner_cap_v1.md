# Task 590 independent audit -- grade-one finite-roster external-owner cap

## Verdict

`PASS_AFTER_REPAIR`

All numerical caps in v462 are correct and remain safe.  The grade-only
elimination needs no synchronized companion, whereas the lower-first
elimination does.  One interface statement nevertheless needs a local type
repair: the boxed `offers = 8,059` is the **global v4 logical-roster cursor**,
not the offer counter of either individual v455/v8 echelon owner.  Treating it
as the latter would not replay v4.  The exact correction is given in section 5
below; it changes none of the byte ceilings or mathematical row/pivot order.

`verified=false` (static/resource audit; no Lean certificate).

## 1. Frozen scope and receipts

I read every commissioned input completely.  The final bytes used were:

| input | bytes | SHA-256 |
|---|---:|---|
| `sol/sol_task_590_audit_r07_grade1_finite_roster_external_owner_cap_v1.md` | 1,353 | `1925b1dd103b184236f23001c91848d70c4ba052fd5e9141881e0bd1e040514b` |
| `sol/proof_r07_grade1_finite_roster_external_owner_cap_v462.md` | 5,904 | `eb295df10a88e759b33f60c5e09970ee13c2317211cbeb0934df26e7ae0d6d8f` |
| `search/d972_r07_a0_first_rung_grade1_v4.py` | 144,552 | `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4` |
| `sol/sol_reply_563_audit_r07_a0_first_grade_merge_hotloop_v4.md` | 10,772 | `753437f782bc02196bccdf44dd6e8e346945ca3d8d39444d17542649b9fe86a9` |
| `sol/proof_r07_cap_bounded_external_owner_v455.md` | 8,086 | `784966e983efcb8b6a72843174d35358832c6abb7a1d0bf2bb7488e2bf691f6f` |
| `sol/sol_reply_584_audit_r07_external_owner_worker_v7.md` | 13,505 | `5ec50e90597faed7bbc47a6857e408bd5cee53caa76d8e1235a147cbde5ccf7a` |

Because v462 refers expressly to the current v8 candidate, I also pinned its
two relevant static artifacts:

| supplemental input | bytes | SHA-256 |
|---|---:|---|
| `search/d972_external_owner_gf3_worker_v8.c` | 12,856 | `e970d0949d07d8398c43ab1ab7c9d0a7e0e99062ed530312243e0e47c699119d` |
| `search/d972_external_owner_gf3_worker_v8.py` | 20,754 | `ece1632945ae02214c6b4f1a3723da1c753053bb275eb90f5babec15c2adcf66` |
| `sol/luna_reply_587_r07_external_owner_worker_v8.md` | 2,464 | `ef04e892824f5bda7c96d9e08fc1e7341ec6dcf79e9839fbdfeef0e3450764f2` |

No real phase, compiler campaign, production state, git, workflow, or GHA was
invoked.

## 2. Section 1 -- roster and widths pass

The sealed ranks recompute exactly as

\[
505+3(503)=2,014,qquad
1,509+3(1,512)=6,045,qquad
2,014+6,045=8,059.
\]

The source code traverses precisely that finite list: its old-block loop has
one logical iteration for each of the 2,014 old basis pivots, followed by one
logical iteration for each of the 6,045 exhausted block pivots.  Neither merge
loop creates actor children.

The physical grade-one width is

\[
4\text{ characters}\cdot2\text{ blocks}\cdot2\text{ components}
 \cdot3\text{ monomials}\cdot504=24,192\text{ trits}.
\]

Four-trit base-three packing therefore gives exactly 6,048 bytes per row.
Consequently every grade basis rank is at most 8,059.  This is a roster cap,
not a claim that the final grade rank attains 8,059.

The lower primary has

\[
4\cdot2\cdot2\cdot504+4=8,068\text{ trits}=2,017\text{ bytes},
\]

and its synchronized grade companion has 24,192 trits = 6,048 bytes.

## 3. Section 2 -- uint16 ancestry passes, but v8 has not adopted it

With pivot IDs numbered from zero, a rank-8,059 basis has largest pivot 8,058.
The largest code is therefore

\[
2(8,058)+(2-1)=16,117<65,536=2^{16}.
\]

Thus the proposed little-endian uint16 encoding is lossless.  The former
4,095/4,096 boundary was a configured v455/v8 service envelope, not a limit of
the encoding.

This does **not** describe the current v8 executable.  The pinned v8 C source
has `#define MAX_RANK 4095u`, and its Python wrapper has
`MAX_RANK = 4095`; the Luna v8 report ends
`EXTERNAL_OWNER_GF3_WORKER_V8_NOT_READY` because no compiler-backed gate ran.
A separately versioned service must raise and check this cap before accepting
`rank_cap=8059`.

## 4. Section 3 -- independent byte accounting passes

For the grade owner, pessimistically allowing all 8,059 logical rows to be
offers and all to be independent gives:

| durable component | exact ceiling (bytes) |
|---|---:|
| packed basis, `8059 * 6048` | 48,740,832 |
| uint16 reduction pairs, `2 * sum(j, j=0..8058)` | 64,939,422 |
| 56-byte transcript headers, `56 * 8059` | 451,304 |
| initial plus per-offer EOF offsets, `8 * 8060` | 64,480 |
| 16-byte lead/opaque-ID rows, `16 * 8059` | 128,944 |
| **grade durable ceiling** | **114,324,982** |

The triangular pair calculation is
\(2\sum_{j=0}^{8058}j=8,059\cdot8,058=64,939,422\).  It is valid because
offer \(j\) can reference at most its \(j\) earlier accepted pivots.

For the 2,014-row lower owner:

| durable component | exact ceiling (bytes) |
|---|---:|
| packed primary plus companion matrices, `2014 * (2017 + 6048)` | 16,242,910 |
| uint16 reduction pairs, `2014 * 2013` | 4,054,182 |
| 56-byte transcript headers, `56 * 2014` | 112,784 |
| initial plus per-offer EOF offsets, `8 * 2015` | 16,120 |
| 16-byte lead/opaque-ID rows, `16 * 2014` | 32,224 |
| **lower durable ceiling** | **20,458,220** |

Their sum is exactly

\[
114,324,982+20,458,220=134,783,202\text{ bytes}.
\]

These are safe explicit ceilings before the small manifests/logs named by
v462.  The combined number is conservative rather than a tight simultaneously
attainable maximum: a lower row accepted into the lower basis is not also
offered to the grade basis.  This does not invalidate the bound, but v462's
word “exact” should mean exact evaluation of the displayed conservative
ceiling, not the minimum possible global bound.  Neither matrix number is a
whole-process RSS ceiling.

## 5. Section 4 -- one required cursor repair; companion and DAG logic pass

The v4 routing is explicit.  For each old row it first reduces the physical
lower coordinate.  It applies the returned lower reduction coefficients to
the grade row in the same order.  If the lower remainder is independent, it
normalizes and retains both the lower pivot and its grade companion.  If the
lower remainder is zero, only then is the grade remainder offered to the grade
echelon.  Block pivots are later offered directly to the grade echelon.

Accordingly, let

\[
\ell=\operatorname{rank}(\text{physical lower owner}).
\]

The three counters are

\[
\boxed{
  \text{global logical-roster cursor}=8,059,
  \quad \text{lower-owner offers}=2,014,
  \quad \text{grade-owner offers}=6,045+(2,014-\ell)=8,059-\ell.}
\]

The total number of C `OFFER` transactions across the two owners is
\(2,014+(8,059-\ell)=10,073-\ell\), not 8,059.  Thus v462 (4.1) is correct
only after `offers` is renamed to the adapter-level logical roster cursor.
It must not be installed as the completion count of either individual owner.
The future finite mode should accept an authenticated finite ID schedule (or
an explicit expected count) per owner; it must not use the actor-closure rule
`origins + 4*accepted`.

This is the complete required repair to sections 4--5:

1. replace boxed `offers = 8,059` by `global_roster_cursor = 8,059` and print
   the two per-owner formulas above;
2. specify old-row routing as lower-first and grade-on-dependent, with a
   checkpoint advancing the global cursor only after that routed item is
   complete and binding both owner prefixes; and
3. require the checker to regenerate all 8,059 **logical** inputs, verify the
   routing, and separately compare each owner's offer count and transcript.

No grade companion is needed.  For every accepted grade row, the transcript
already records its ordered reductions, pivot, lead, leading coefficient and
scale; the authenticated opaque ID selects either the old-connection origin
or the block-pivot origin.  Together with the stored normalized grade basis,
this is exactly the information in `physical_grade_dag`.

The lower owner is different: its companion remainder is the grade vector
after the identical lower reductions, and a newly accepted lower pivot's
companion must receive the identical normalization scale.  Without the
synchronized companion matrix, later lower dependencies would not produce
the v4 grade connections.  V462 states this distinction correctly.

Using global roster IDs also preserves ancestry.  Lower-accepted IDs produce
`physical_lower_dag` nodes; lower-dependent old IDs may reappear, in the same
order, as grade-owner `old_connection` origins; the final 6,045 IDs select
block pivots.  Gaps in the grade owner's ID stream are harmless.  No row is
reordered, and the first-lead reducer therefore returns the same pivot order,
member predicate and dual as v4.

## 6. Sections 5--6 -- bounded consequence only

After the cursor repair, the two proposed interface families are sufficient
at the resource level: raise the independently checked rank envelope to 8,059,
and add a finite scheduled-roster mode without weakening actor-closure mode.
The existing width maxima already cover both grade-only and lower/companion
rows.

This is not a readiness or performance result.  Current v8 rejects rank 8,059,
its compiler/interoperability/durable/cursor gates remain unrun, and no
grade-one adapter or independent 8,059-row checker exists.  V462 itself labels
the adapter unimplemented and requires a compiler benchmark before any
wall-time claim.  Structural removal of Python per-pivot dispatch does not
prove a net runtime improvement, and no MEMBER/NONMEMBER or downstream
mathematical terminal follows.

No proof, producer, worker, checker, workflow, v220, or production artifact
was changed.  The sole worktree write is this commissioned reply.

PASS_AFTER_REPAIR
