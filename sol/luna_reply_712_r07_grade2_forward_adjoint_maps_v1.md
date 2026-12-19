# Luna reply 712: grade-two forward/adjoint map compiler v1

## Delivered files

Only the three requested files were created:

| file | bytes | LF | CR | final LF | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_grade2_forward_adjoint_maps_v1.py` | 42,763 | 928 | 0 | yes | `944ab92b4142ee58c24b6f570081e7a0785c0997a5a5bbf9c6b6dd126a6b77c3` |
| `search/check_d972_r07_grade2_forward_adjoint_maps_v1.py` | 40,753 | 806 | 0 | yes | `373c7fcc47faabc6957a7713c51cf4edeef0224c60269350e65e27d5c0aab5df` |
| `sol/luna_reply_712_r07_grade2_forward_adjoint_maps_v1.md` | measured after sealing | measured | 0 | yes | measured after sealing |

## Frozen inputs

The producer and checker independently authenticate the four requested source
pins before building a context:

| source | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_a0_first_rung_grade2_prebuild_v1.py` | 145,917 | `acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8` |
| `search/check_d972_r07_a0_first_rung_grade2_prebuild_v1.py` | 80,693 | `fc6f9976b4e3164d4dff31c05256750ddb4758856f39ac5b1fceb43249fbdecf` |
| `search/d972_r07_a0_first_rung_grade1_v4.py` | 144,552 | `1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4` |
| `scratchpad/a0_paper_words_v1.json` | 115,928 | `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893` |

The local marking input is additionally pinned to
`625b4d11ca882c9419d9e0d78510bf323a117673722b8dd9ec7d7e85554267ba`.
The word receipt checks 44 relators, the 760-letter `g760`, and relator digest
`7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8`.

## Implementation

The coordinate compiler uses `V_a = 36,288` and `P = 48,384`, with the exact
character, actor, six-monomial, component, PSL-index, and six occurrence
orders.  It reconstructs the marked quotient and PSL order 504 locally.  Each
`T_fwd(a,t)` and `B_fwd(a)` is emitted as canonical sorted JSONL triples
`[source,destination,coefficient]`; duplicate pairs are combined modulo 3 and
zero sums removed.  `T_adj` and `B_adj` are mechanically transposed from those
same canonical entries.  The B compiler processes all six tagged occurrences
before physical aggregation and never acts on an aggregated row.

`--emit DIR` writes the 40-table exact roster (20 forward maps and 20
adjoints), per-table counts, body/full byte lengths, SHA-256 values, canonical
EOF markers, progress counters, elapsed time, peak RSS, atomic table files,
and an atomic manifest-directory rename.  The manifest binds dimensions,
orders, occurrence triples, the six reconstructed prefix values and digest,
all table receipts, complete inverse/transpose/coverage identities, source
pins, and all false downstream flags.

The checker has no producer/Task565/shared-arithmetic import.  It independently
rebuilds quotient, transport, prefix, sparse maps, adjoints, and identities,
then parses every table record in order through its EOF marker.  It rejects
wrong order/sign/prefix/permutation, duplicates, coefficient changes,
truncation/trailing bytes, bool-as-int metadata, roster changes, and any true
downstream claim.  A checker PASS marker is returned only after a complete
entry-by-entry match.

## CLI and bounded evidence

```text
python search/d972_r07_grade2_forward_adjoint_maps_v1.py --selftest
python search/check_d972_r07_grade2_forward_adjoint_maps_v1.py --selftest
python -m py_compile search/d972_r07_grade2_forward_adjoint_maps_v1.py search/check_d972_r07_grade2_forward_adjoint_maps_v1.py
```

All three commands passed.  Both live selftests used their own compiler,
parser, sparse application, transpose, and inverse kernels and reported
exactly `fixture_rejection_count=2` (one truncation and one trailing-byte
mutation).  Each covered coefficient 2, duplicate cancellation, nontrivial
prefix, both inverse pairs, monomial mixing, transpose orientation, and EOF
mutations.  A bounded four-actor/four-aggregation-coordinate smoke comparison
against the audited translation also passed; no phase runner was called.

No `--emit` run was performed locally, as required.  Its actual map build is
deferred to GHA.

```text
ACTUAL_MAP_BUILD=DEFERRED_TO_GHA
GRADE2_DECISION=NOT_RUN
verified=false
```

`R07_GRADE2_FORWARD_ADJOINT_MAPS_V1_CANDIDATE`
