# Luna Task734 -- canonical 8,059-row P1-DAG degree-two lift producer v1

Role declaration: Luna.  Implement the result-independent producer for the
paper-closed v483+v486 canonical lift.  This task stops at the complete
file-backed 8,059-row lift cache and its literal ancestry; it does not build
the v485 connection transducer, 32,280 final defects, CEGAR, or any grade
decision.  Do not run the real five-artifact build locally, create a workflow,
or perform git/GHA operations.  Reply only to the specified file.

## 1. Required sources

Read fully before implementation:

```text
sol/proof_r07_grade2_p1_componentwise_semantic_replay_v482.md
sol/proof_r07_canonical_p1_dag_degree2_lift_v483.md
sol/sol_reply_716_audit_r07_v483_canonical_dag_lift.md
sol/proof_r07_canonical_p1_dag_degree2_lift_text_repair_v486.md
search/d972_r07_grade2_p1_componentwise_semantic_replay_v4.py
crosscheck/check_d972_r07_grade2_p1_componentwise_semantics_v2.py
search/d972_r07_a0_first_rung_grade1_v4.py
search/d972_r07_a0_first_rung_grade2_prebuild_v1.py
sol/sol_reply_568_audit_r07_a0_grade2_prebuild_v1.md
```

The load-bearing correction is v486: a new packet raw origin has a generally
nonzero P1 packet, so the complete filtered `P_lambda` acts before reduction.
Never call or copy the legacy Task565
`origin_full_lift -> full_lower_zero` packet branch.

## 2. Output and import boundary

Create only:

```text
search/d972_r07_canonical_p1_dag_degree2_lift_v1.py
sol/luna_reply_734_r07_canonical_p1_degree2_lift_producer_v1.md
```

The producer may import the accepted grade1-v4 and legacy precision-two
modules by exact path and literal SHA after hashing their bytes.  It may reuse
only independently typed primitives such as source coordinates, seed
evaluation, full filtered word action, precision-two actor action, packing and
read-only P1 artifact parsers.  Its production call graph must exclude the
legacy `origin_full_lift`, `build_b1_degree2_lifts`, `full_lower_zero` packet
gate and every Task565 physical/module builder.  Include an AST/callable trap
in selftest for those exclusions.

## 3. Production interface and authentication

Provide mutually exclusive modes:

```text
--selftest
--build --prepare-root PREP --block-roots B0 B1 B2 B3 \
        --semantic-receipts PREP_R B0_R B1_R B2_R B3_R JOIN_R \
        --out DIR
```

Actual mode must:

1. require a fresh external output directory and use atomic temp-to-final
   promotion;
2. authenticate the exact Task554 prepare/four-block roots with the same
   canonical body/blob, source-run/head, count, offset, DAG, lead, expression,
   and EOF gates already accepted by v482/Task709;
3. authenticate the six semantic receipts and terminal join, including exact
   `65340` obligations, ranks `2014+6045=8059`, order
   `[0,505,1008,1511,2014,3523,5035,6547,8059]`, accepted producer SHA and
   all downstream flags false.  A workflow will later pin the actual run and
   receipt hashes; the program must expose an immutable launch-manifest input
   or equivalent exact parent binding rather than trusting file names;
4. reject bool-as-int, forward DAG references, duplicate/out-of-range
   reductions, noncanonical JSON, missing/trailing bytes and any parent/hash
   mismatch before allocating the large cache.

Do not assemble an `8059 x 96776` matrix and do not retain decoded copies of
all rows.

## 4. Exact canonical recursion

Use global order

```text
old: 0,505,1008,1511,2014
new: 2014,3523,5035,6547,8059.
```

For each authenticated node, construct the complete precision-two raw origin:

- old projected seed: exact seed evaluation followed by its pinned complete
  filtered character word-sum;
- old/new actor: exact precision-two source action on its earlier parent's
  complete lift, retaining the triangular contribution from P1;
- new packet: reconstruct the complete old seed/transition defect, whose P0
  and auxiliary parts vanish but whose four-character P1 packet generally
  does not; apply the full filtered `P_lambda`; compare its complete P1
  truncation byte-for-byte with the authenticated packet.

Then apply exactly the node's ordered prior reductions and common scale:

```text
tilde_b_i = scale_i * (raw2(origin_i) - sum q_ij tilde_b_j).
```

After every node compare the complete P0/P1/auxiliary truncation with its
authenticated lazy P1 row.  All four characters and six degree-two monomials
remain coupled.  A mismatch is a hard semantic rejection, never a guessed
repair.

## 5. File-backed cache and receipts

Write exactly one canonical packed 145,152-trit degree-two row per global
node: 36,288 bytes, total `292,444,992` bytes for 8,059 rows.  Use mmap or
positioned file reads for completed rows and only one decoded raw row plus one
accumulator; no Python list of all decoded rows.  Canonical four-trit bytes are
0..80 with no padding at this width.

For every append bind node id/origin, complete ordered reductions and scale,
P1-row digest/truncation comparison, packed offset/length/SHA, raw-origin
inputs, predecessor digest and rolling ancestry digest.  Use a flat binary or
JSONL instruction stream rather than one nested coefficient object.  Finish
only at cursor 8,059 and exact EOF.  A resource cap/interruption is
`UNKNOWN_RESOURCE`; it is not a partial lift certificate.  Emit progress at
least every 128 rows with cursor, phase, elapsed seconds, durable bytes and
RSS.  Cap values come from environment variables and must not silently change
the mathematics.

The final manifest must bind executable/import hashes, all raw and semantic
parents, dimensions/order, exact cache/instruction receipts, cursor 8,059,
and false claims.  It may state only
`CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE` and
`independent_checker=false`, `verified=false`.

## 6. Bounded live selftest

Drive the production validators/recursion on a tiny typed DAG covering:

- projected seed and actor origins;
- a packet raw origin with nonzero P1 before full filtered projection;
- exact packet-byte comparison;
- an actor whose degree-two result changes when the parent's P1 triangular
  contribution is omitted;
- ordered reduction and scale 2;
- prior-only order, truncation mismatch, packet mutation, bad sign/character,
  forbidden legacy packet helper, padding/packing, EOF and output isolation.

The fixture must fail under the legacy `full_lower_zero` packet premise and
pass under v486.  Run only `py_compile` and `--selftest`, with bytecode cache
outside the repository.  Do not build the real 292,444,992-byte cache locally.

## 7. Reply boundary

Reply only to:

```text
sol/luna_reply_734_r07_canonical_p1_degree2_lift_producer_v1.md
```

Report exact files/bytes/LF/final-LF/SHA, imports and excluded call graph,
cache/resource architecture, fixture coverage and commands.  State clearly:

```text
ACTUAL_8059_ROW_LIFT_REPLAY=NOT_RUN
CONNECTION_EOF=NOT_RUN
GRADE2_DECISION=NOT_RUN
A0/COMMON/COFINAL/FAKE/IHARA=NOT_DECLARED
verified=false
```
