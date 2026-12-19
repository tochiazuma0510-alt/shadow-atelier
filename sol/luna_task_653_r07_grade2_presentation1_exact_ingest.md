# Luna Task653 — exact Task554 Presentation1 ingest and structural replay

## Role and exact slice

You are Luna. Continue the Task650 grade-two-specific pre-join candidate, but
implement only the first finite missing slice from Task647 section 1.2 and
steps 2--3: exact Task554 parent authentication, canonical state/blob parsing,
and structural reconstruction of the ordered 8,059-row `Presentation1`.

Read Task647 and Task650 replies in full. Do not implement precision-two
lift/defect/maps, connection, CEGAR, or the Task640 result-dependent join in
this task. Do not edit Task565. Do not build a generic grade-e framework.

Authorized implementation files are the existing Task650 producer, checker,
and inert workflow:

- `search/d972_r07_grade2_specific_owner_prejoin_v1.py`
- `search/check_d972_r07_grade2_specific_owner_prejoin_v1.py`
- `.github/workflows/d972-r07-grade2-specific-owner-prejoin-v1.yml`

Update `sol/luna_reply_650_r07_grade2_specific_owner_prejoin_v1.md` to reflect
the new honest boundary, and write only
`sol/luna_reply_653_r07_grade2_presentation1_exact_ingest.md` in addition.

## Exact immutable Task554 service receipts

All five inputs belong to run/attempt `33677346616/1`, push event, branch
`sol/r07-explicit-lift-20260825`, head
`22c6dddb43d107c05e65f53ad898823ae8ebe276`. They are unexpired through
`2026-12-01T20:06:55Z`.

| phase | artifact id | exact artifact name | archive bytes | archive digest | state-body SHA-256 |
|---|---:|---|---:|---|---|
| prepare | 9865061266 | `task554-grade1-v3-prepare-33677346616-1` | 204360988 | `sha256:da8bfec6a03cac65de40ba8c4f79cde687fd2629edb3c3965fd972ecf96cc2f4` | `1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865` |
| block 0 | 9865238399 | `task554-grade1-v3-state-block-0-33677346616-1` | 81729645 | `sha256:2a8e63a4270bf4052c7fd8763d7828fc17dd6b94c88854bacde1e94082cd5838` | `9ebcc7ad1141c20aeaff82eb4a83a9489dc492b30220547f23526b4fcdd8dc74` |
| block 1 | 9865242284 | `task554-grade1-v3-state-block-1-33677346616-1` | 82259824 | `sha256:849321b79f0e3ea3c9a3f9c9dad43de2b3aaa571163456abc702476e322714fb` | `d783bbe6c92c15a241eb78d0b25bca5e7c00f60799ce82f6df8b1d3ee7a202f6` |
| block 2 | 9865193269 | `task554-grade1-v3-state-block-2-33677346616-1` | 82200189 | `sha256:d2cdf8245d58a384bebfd516135e07930fe26c21c2c1cab130dfa6c3c7f2854d` | `a6dcc904fc3e9daae008f72de7e83ffadcd39055d557621b9cdf06baea0e83ac` |
| block 3 | 9865239848 | `task554-grade1-v3-state-block-3-33677346616-1` | 82266526 | `sha256:87547101ede2fb48619a069de958c08cbb3cb0ee6c0990090234005aacd05b92` | `642a4ec0ad6ad4ea659e84330e34006c767ca029203446cb64a17c151fefdb01` |

The overall workflow run failed later in its unrelated joint-fibre job; these
five producing jobs individually succeeded. Do not treat the failed downstream
merge or Task565 as authority.

## Required implementation

1. Translate only the canonical state/blob readers and packed row primitives
   authorized in Task647 section 2 from the pinned grade1-v4 producer and the
   independent full-routing-v2 checker. Producer and checker must not import or
   execute one another. The checker reconstructs its own parser and arithmetic.
2. Require canonical HEAD/body linkage, exact body hashes above, exact common
   embedded input manifest/pins, exact block-to-prepare linkage, exact phase
   filename set, and every declared blob filename/shape/byte count/SHA. Reject
   extras, omissions, path escape, aliasing, truncation, trailing bytes, and
   noncanonical JSON.
3. Reconstruct the fixed ordered object
   `P1=(b_0,...,b_8058)` in `F3^96776`, including the eight auxiliaries, with
   offsets `0,505,1008,1511,2014,3523,5035,6547,8059`. Require old ranks
   `505,503,503,503`, new ranks `1509,1512,1512,1512`, exact total rank 8059,
   block attempt counters `14268,14280,14280,14280`, and FIFO EOF.
4. For every real row, stream/replay structural properties: nonzero; entries in
   F3; its declared lead is the actual first nonzero coordinate, distinct and
   in range; normalized lead coefficient; stored scale; and every reduction /
   literal-prior-only DAG reference is strictly topologically prior. Do not
   retain Python object forests or a duplicate dense basis. Expose a read-only
   charged `Presentation1` row/DAG interface for the next task.
5. Implement live tiny fixtures through these exact production validators for
   all charged failure modes, including swapped block, wrong parent/body/blob
   digest, extra/missing file, shape/EOF/trailing byte, coefficient 2,
   zero/dependent/duplicate/nonmonotone lead, forward/cyclic DAG edge, bad
   scale, and wrong offsets/ranks/counters.
6. Keep Task640 join fields null and fail-closed. Keep workflow inert. Extend
   the inert workflow so its future production path downloads the five exact
   artifact names from the exact run and passes their directories to both
   executables, while bounded selftests require no network and no real
   production-sized data.

This task does not claim that the 44 seed and `4*8059` semantic equalities have
been replayed; expose exact counters/slots for them as pending and return
`PRESENTATION1_STRUCTURAL_READY`, never grade-two MEMBER/NONMEMBER.

## Bounded validation and reply

Run only serial syntax/selftests, safe YAML parse, forbidden shared import/exec
scan, inert-guard/action-pin scan, and bounded memory evidence. No heavy local
run, no parallel Python, no GHA/git.

The designated Task653 reply must list exact paths/bytes/LF lines/SHA-256,
commands/outcomes, live mutation count, structural counters and memory design,
and all still-pending Task647 components. End with
`READY_FOR_SOL_STRUCTURAL_AUDIT` or `NOT_READY`. This remains candidate work;
do not call it cross-checked or verified.
