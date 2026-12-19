# Luna reply — Task774 A4 bordered-resume repair v4

## Result

Implemented the six Task766 reached-path repairs in the four requested,
versioned outputs only.  The v434 mathematics, candidate order, roster, caps,
row-26 authority, and claim boundary remain inherited and byte-pinned.  No
archive, production search, GHA dispatch, network, git operation, or delegated
agent was used.

## Reached-path repairs

1. v29 ordinary records/events, optional segment queries, physical queries,
   row events, and terminal records are bound to the authenticated cursor
   derived `R:<row>`; row transitions require the preceding terminal.
2. v29 performs one envelope pass and one validate-and-apply pass.  The latter
   uses the current reducer for every candidate, inserts accepted B rows before
   the next candidate, advances query state, and compares the complete HEAD
   (cursor, open query, ranks, cumulative and semantic counters, digests,
   epoch, record/event/dual counts, terminal list, and completion state).
3. v29 keeps one packed B owner, immutable K, one current shard body, and
   compact scalar shard metadata.  Full target/source-word/bridge objects and
   duplicate metadata/path lists are not retained.  Boundary and combined
   scales are separate and preserve authenticated `2/1` migrations.
4. v39 authenticates/materializes the ordinary continuation, origin, archive,
   physical HEAD/tail/chain, counters, authority, and exact no-progress
   relation without constructing K, and returns the typed
   `ordinary_continuation` consumed by the inherited `UNKNOWN_RESOURCE` route.
5. v39 removes the installed row-27-only gates: it authenticates a genuine
   producer row-27 origin, permits sequential physical rows and query resets,
   and binds true final EOF to the last terminal.
6. v39 rebuilds nonempty K independently from reduced words, discrepancy raw
   grammar, checker-side `rho0`/`rho1` arithmetic, `psi`, and `h2_word` rows.
   The positive constructor and B+K comparison use rebuilt objects/streams;
   producer positive subobjects and K are not copied back for comparison.

Route selection is bound to status, terminal, completeness, checkpoint type,
physical reference, and (for RESOURCE) the authenticated authority.

## Bounded evidence

Commands run from the repository root (all exit 0):

```text
python -B -m py_compile search/d972_r07_word_independent_successor_kernel_v29.py crosscheck/check_d972_r07_word_independent_successor_kernel_v39.py
python -B search/d972_r07_word_independent_successor_kernel_v29.py --fixture
python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v39.py --fixture
```

Producer fixture: `status=PASS`; controls for mixed row ID, sequential
duplicate/coset, honest `R:28`, forged HEAD, migrated `2/1` scales, RESOURCE
downstream type, two physical rows, and one packed B owner are true.  Installed
call counters are `restore_files=1`, `envelope_pass=1`, `direct_restore=1`,
`apply_pass=1`, `shard_decodes=2`, `candidate_reduce=2`,
`query_transitions=1`, and `head_compare=1`; no third shard pass is added.

Checker fixture: `status=PASS`; all nine requested controls are true,
including fabricated-K rejection and an actual call to the installed positive
constructor followed by the full compact B+K comparison.  It reports
`k_rebuild=1`, `positive_compare=2`, `positive_route=4`,
`physical_validation=1`, and `resource_validation=2`; the bounded replay
never opens the real archive.

## Exact identities

| output | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v29.py` | 82409 | `bb74680a0ae4d79408d748f49e25e29e657f4aee122009d7407870e08c535466` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v39.py` | 97137 | `9c1cf7c5e60d3b6496fb48c06dfa69efe5d69026205f31e2c30fce188ee54d02` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v51.g` | 13053 | `14fb37c8bf0b52fdf12d3332c8fb862019701e38e51323df5460aa3cd8e51f84` |

Transitive frozen pins remain v28 `88560/60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb`,
v36 `39762/7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb`,
and generated owners v28 `365327/eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14`
and v36 `348399/3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff`.

The candidate is ready for Sol's hostile audit; fixture success is not a
production-progress claim.

READY_FOR_SOL_AUDIT=yes
