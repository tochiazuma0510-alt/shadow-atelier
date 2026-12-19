# Luna Reply 806 — targeted grade-two streaming join v4

## 1. Disposition

`READY_FOR_HOSTILE_REAUDIT`

The bounded v4 repair is implemented in the two commissioned executables.  No GHA run, workflow change, git operation, or 8,059-row production run was performed.

## 2. Producer repair

- `Presentation1` now owns one instruction handle and one cache handle.  Node `i` is accepted only when `i == cursor + 1`; exactly one canonical instruction line and its one 36,288-byte cache row are consumed and fed once into the rolling stream/cache digests and predecessor/ancestry state.
- `basis` consumes the current record/row, reconstructs Task554 precision one once, and stores only a compact descriptor.  `basis_descriptor` no longer reads an instruction.
- Recursive flattened ancestry was removed.  Each instruction emits one `compact-global-dag-node.v1` root containing its ordered direct parents, origin, reductions, scale, row receipt, predecessor, ancestry, and descriptor digest.
- `connection_descriptor(..., lift=...)` was removed.  The production connection path necessarily invokes owned `lift2(node)`.
- Public MEMBER and NONMEMBER terminals hard-stop at `NOT_READY:implementation.physical_column_generator`.
- The first honest source/physical boundary remains exactly `NOT_READY:implementation.physical_lift.occurrence_aggregation`.

## 3. Checker repair

- P1 is parsed and authenticated in one forward pass.  The checker retains compact per-node metadata and direct-parent closure only.
- A requested degree-two row is obtained by a fixed seek to `node * 36_288`; instruction/cache prefixes are never rescanned.
- Each distinct Task554 node is reconstructed at most once; later uses consume its compact precision-one receipt.
- The checker compares the producer compact root exactly with independently parsed origin, ordered reductions/direct parents, scale, row receipt, predecessor and ancestry.  It also enforces `connection.offer == connection.lift2.node` and exact left-to-right equality of every orbit `word_path` with `actor_word`.
- Accounting exposes `instruction_lines_read`, `cache_rows_read`, `direct_cache_seeks`, `distinct_task554_reconstructions`, `dag_nodes_parsed`, and `dag_nodes_emitted`.
- Production MEMBER/NONMEMBER both hard-stop until the independent physical-column generator exists.  A separate tiny complete NONMEMBER gate checks all mandatory families, typed dual width, every pairing, fresh-rho pairing, EOF column digests, and separator rolling digest.

## 4. Exact old/new work

For `N = 8,059`:

- Old producer instruction/cache prefix rescans: at least `4 * sum(i+1) = 129,911,080` cache-row reads.  Old recursive transitive-DAG expansion has worst nested-prefix work `N(N+1)(N+2)/6 = 87,267,767,990` and repeated quadratic-history output.
- New producer complete chronological pass: exactly 8,059 instruction-line reads and exactly 8,059 cache-row reads, `O(N)` stream work plus `O(N+E)` compact direct-edge descriptors; no transitive flattening.
- Old checker per-node prefix reopen: `sum(i+1) = N(N+1)/2 = 32,477,770` row reads in addition to parent authentication.
- New checker: exactly 8,059 instruction parses/cache reads in its one independent authentication pass, then `K` fixed-offset cache seeks for `K` requested rows; `O(N+K)`.  Task554 reconstruction count is at most one per distinct requested node.

No hidden `sum(1..8059)` scan or recursive ancestor expansion remains in v4.

## 5. Bounded mutation results

Both selftests passed.  The targeted checks include:

- two distinct individually valid rows plus two canonical chained records: honest order accepted; exchanging only cache positions rejected at row binding;
- separate wrong degree-two width rejected by both producer and checker;
- cache-byte, offset, precision-one and grade-substitution mutations rejected;
- mismatched orbit actor/path encoding rejected by the exact path rule;
- incomplete production MEMBER/NONMEMBER rejected with the physical-column-generator boundary;
- tiny complete NONMEMBER accepted only by the private bounded gate;
- omission of each mandatory family (`connection`, `orbits`, `dual`, `pairings`, `separator`) rejected;
- one changed pairing rejected.

## 6. Commands and receipts

Executed only:

```text
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v4.py search/check_d972_r07_targeted_grade2_owner_generated_join_v4.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v4.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v4.py --selftest
```

All exited 0; both selftests reported `selftest=PASS` and `verified=false`.

| file | bytes | LF | CR | BOM | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v4.py` | 114006 | 2431 | 0 | no | `8db9d5eb10cda8f662d72faad1e9369bf40b8c4129fc42408c4d53f58a358359` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v4.py` | 71011 | 1482 | 0 | no | `3c29bdd4361c1c4c0ec0c80cca2a253912862c50de159f82faf02396008b08d2` |

## 7. Claim boundary

Fresh rho2, grade-two MEMBER/NONMEMBER, A0, COMMON, compatible lift, fake, and Ihara are not claimed.  This is an implementation/cross-check boundary only; `verified=false`.
