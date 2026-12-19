# Luna Task787 reply — targeted grade-two join core v1

## Verdict

`NOT_READY:join_key.selected_physical_to_p1_instruction`

`verified=false`.

The implementation reaches and authenticates both parent boundaries, then
stops at the first missing result-independent join datum.  It does not run a
production calculation, GHA, git operation, or large local computation.  It
does not invent a rho2 hash, run id, rank, or terminal.

## Authorized files

| file | bytes | LF lines | CR lines | SHA-256 |
|---|---:|---:|---:|---|
| `search/d972_r07_targeted_grade2_join_v1.py` | 36,390 | 802 | 0 | `5095aca34bda30e2ffbe5d31958714f7c6e439e5aad0717864beccd44b8216a` |
| `search/check_d972_r07_targeted_grade2_join_v1.py` | 28,957 | 634 | 0 | `7096cef9d8c87c57f9587ec0adfc23d9310c8a9b50bc34d46b2f398b00085876` |

The receipts above were measured from the final UTF-8 files in the workspace.
The reply file itself is not given a self-referential digest.

## Implemented prefix

1. The producer and checker independently parse a canonical launch manifest
   with two separately named parent directories and explicit durable/resident
   caps.  Every named manifest, payload file, and rho2 checker receipt is
   checked as a regular file with exact declared byte count and SHA-256.
2. The Task640 parent gate accepts only the v5 candidate schema, the v6
   checker schema/marker, the 12,096-byte packed rho2, 48,384-byte dense rho2,
   32,260-byte all-zero lower blob, canonical roots linkage, packing
   round-trip, occurrence contract, and all false claim flags.
3. The canonical-P1 parent gate accepts only the v6 candidate schema.  It
   checks the fixed 8,059-row/145,152-trit layout, global order, actor and
   monomial order, false flags, the 292,444,992-byte packed cache, and the
   instruction receipt.
4. The P1 stream is consumed once in lockstep: each packed row is hashed and
   checked against its instruction row; each instruction has the exact
   position, raw-origin component digests, prior-only reductions, origin
   kind/range, scale, predecessor, rolling ancestry hash, and canonical LF
   encoding.  EOF, row count, cache digest, instruction digest, and final
   rolling ancestry head are required.
5. The bounded core includes packed GF(3) arithmetic, coefficient-2 packing,
   a reference echelon retaining raw descriptors separately from normalized
   pivots, strict rank increase, exact MEMBER coordinate replay, and
   rejection of incomplete four-character NONMEMBER EOF receipts.

## First absent datum

After the two parent streams pass, the current v5/v6 rho2 schema and v7 P1
schema contain no mapping from a selected physical row in
`F3^48384` to the corresponding P1 instruction/origin ancestry.  In
particular, neither parent supplies a canonical launch `join_key` object with
the following exact fields:

```text
schema = d972.r07.targeted-grade2-join-key.v1
physical_width = 48384
instruction_nodes
origin_ancestry_sha256
expression
```

The producer therefore fails at
`NOT_READY:join_key.selected_physical_to_p1_instruction`; it does not infer a
cache row from a physical coordinate and does not fall back to Task565
closure.  If a caller later supplies this key, the next deliberately
separate boundary is the authenticated physical forward/adjoint replay map;
that map is also absent from the two current parent schemas and is not
silently synthesized here.

## Bounded checks

```text
python -B search/d972_r07_targeted_grade2_join_v1.py --selftest
=> {"coefficient_2":"PASS","incomplete_nonmember_rejected":"PASS",
    "member_replay":"PASS","packed_roundtrip":"PASS",
    "raw_normalized_ancestry":"PASS","selftest":"PASS",
    "strict_rank_increase":"PASS","verified":false}

python -B search/check_d972_r07_targeted_grade2_join_v1.py --selftest
=> {"coefficient_2":"PASS","incomplete_nonmember_rejected":"PASS",
    "join_key_absence":"PASS","member_coordinates":"PASS",
    "packed_roundtrip":"PASS","selftest":"PASS","verified":false}
```

No workflow or fire token is authorized by this task.  The result remains a
candidate-prefix implementation pending the two actual parent terminals and
a hostile audit.
