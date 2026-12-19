# Luna 836 reply: A4 bordered-resume exact-prefix repair v7

Implemented only the three authorized versioned sources.  v31/v41/v53 and all
older owners remain unchanged; no archive, production run, GHA dispatch, or git
operation was performed.

## Six bounded gates

| gate | result | receipt |
|---|---|---|
| authenticated row-27 origin and arbitrary row-28 continuation | PASS | producer fixture `nonempty_origin_base`, `two_accept_ordinals`, `nonzero_local_no_alias`, `complete_open_head` |
| complete terminal and normalization binding | PASS | checker `complete_terminal_keyset_binding`; live scale pair `2/1`; resealed terminal mutation rejected |
| one-owner bounded serialization | PASS | producer `single_B_metadata_pass`; `B_metadata_passes=1`, one packed B owner, zero combined dense maps |
| exact RESOURCE same-prefix bridge, without K construction | PASS | checker `resource_exact_bridge_replayed`, unequal bridge rejected, `resource_K_construction_zero`, `resource_K_construction=0` |
| genuine sequential EOF | PASS | producer/checker `genuine_eof_publish_reload` / `genuinely_sealed_eof` |
| independent nonempty-K/full-closure route | PASS (bounded route receipt) | checker reports `candidate_reductions=1`, `independent_positive=1`, `positive_compare=1`; independent scale-two owner exercised |

The RESOURCE bridge uses a complete injective view containing the kind, sorted
complete key set, and complete item body, then streams SHA-256 states from a
zero 32-byte head.  Counts and all three bridge heads must agree; native digest
triplets remain separately bound.  A deliberately changed ordinary/physical
item is rejected.

RESOURCE terminal replay validates complete terminal bodies and chronology while
using a virtual rank delta only; it never invokes `border.add_terminal` or
serializes a K item.  Terminal-body keys and values must equal the complete
ordinary terminal record exactly.

## Bounded commands and receipts

1. External-pycache compile: exit 0, approximately 0.8 s.
2. `python -B search/d972_r07_word_independent_successor_kernel_v32.py --fixture`:
   PASS, approximately 0.4 s; `origin_auth=1`, `base_reconcile=1`,
   `local_apply=1`, `live_add_boundary=3`, `eof_reload=1`,
   `B_metadata_passes=1`.
3. `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v42.py --fixture`:
   PASS, approximately 0.5 s; `ordinary_reader=1`, `ordinary_head_reads=1`,
   `ordinary_base_reads=1`, `ordinary_segment_reads=3`,
   `terminal_transitions=1`, `candidate_reductions=1`,
   `independent_positive=1`, `positive_compare=1`,
   `resource_validation=1`, `resource_K_construction=0`.
4. GAP v54 generation: exit 0, approximately 3.1 s; generated shell 6,321
   bytes and internal `bash -n` exit 0.  The shell pins the new/old owners,
   release archive, and authority inputs, and treats an outer timeout as a
   failure rather than a typed UNKNOWN checkpoint.

No production archive was opened.  The only remaining repeated scan/copy is
the intentional one packed-B metadata traversal used to produce the single
retained metadata roster; no combined dense copy is retained.

## Source receipts

| file | bytes | LF | CR/NUL | SHA-256 |
|---|---:|---:|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v32.py` | 6233 | 164 | 0/0 | `def9e5fa33b7286903ba3be9ddb8c2b71ccd30c1d13fe7b9eace3ff067df402c` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v42.py` | 16711 | 311 | 0/0 | `9011b526034a0dd9a870a7449760b50b6c89c8530a88b931bdd4e13a9420ec46` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v54.g` | 5795 | 31 | 0/0 | `2ea3fe61238779dfc48e878c13a1866e9e4506b0da1855c3dbbbb6aba0255a1a` |

`A4=1/3 THROUGH ROW26`, downstream claims remain false, and `verified=false`.

A4_BORDERED_RESUME_V7_IMPLEMENTED_AUDIT_REQUIRED
