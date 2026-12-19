# Sol(max) Task679: Task678 F668-3 roster-binding audit

## Verdict

`verified=false`

The narrow F668-3 roster-binding slice passes.  This is a bounded static and
metadata audit only: it does not promote the Task666 terminal, change v220, or
decide F668-4 through F668-7.  The first-rung numerator remains `1/6`.

## Audited inputs

| path | bytes | LF lines | SHA-256 |
|---|---:|---:|---|
| Task678-reviewed `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | 18,330 | 205 | `35e984dd61aa165f53381b4e39910ec437c38212e93d994042c153407129fe69` |
| `sol/luna_task_678_r07_grade2_prepare_roster_binding_slice.md` | 1,393 | 28 | `a5f4418e85b62ca2176080bd3bef028b932041d8c311c27bc9acc3a3308b3246` |
| `sol/luna_reply_678_r07_grade2_prepare_roster_binding_slice.md` | 1,152 | 21 | `85393deabaedda2b664d7c1f70a8e613b19aab53ea86a6bcb31e93f0da2fdbf2` |
| accepted Task677 reply | 4,442 | 102 | `b7a6372aa55d90c4251f8490bf696c64fbe7badecad8672f93f6f9db1e0cbdce` |

All four inputs had a final LF.

## Production roster contract

The factored `validate_prepare_roster` is called by real `ingest_prepare`
after the accepted Task673 input-binding gate and before receipt enumeration
and the accepted Task676 typed-blob authentication.  It enforces:

- exactly four old blocks and four packets, both in the ordered character
  roster `[[0,0],[0,1],[1,0],[1,1]]`;
- for old block position `i`, `character_index == i`, the block character and
  nested record character both equal roster character `i`;
- cursor-derived spans `(2064,2056,2056,2056)`, hence exact half-open ranges
  `[0,2064]`, `[2064,4120]`, `[4120,6176]`, `[6176,8232]` and final cursor
  `8232`;
- an origin list of cardinality 8,232, every entry a dictionary whose `id`
  equals its enumerated list index, plus a fresh canonical SHA-256 over the
  whole list equal to `defect_origin_sha256`;
- for packet position `i`, the corresponding ordered character,
  `origin_count == 8232`, and `origin_sha256` equal to that same freshly
  computed digest, before any packet blob is authenticated.

Thus no old-block range, declared origin digest, packet count, or packet
digest is trusted independently of the roster/origin object it is meant to
bind.

## Actual metadata and mutation evidence

A bounded parse of the fixed prepare body metadata passed the same production
validator.  It contained four old blocks, four packets, and 8,232 origins;
the cursor increments were `2064,2056,2056,2056`, all origin identities were
sequential, and the independently recomputed canonical origin digest was
`3d36d36feab4244c441a2790fe01357e39f18fc2761b7895581946b73a664353`.
All four packet character/count/digest triples matched it.  No packed blob was
opened and no 200 MB replay was performed.

`roster_fixture` first sends an accepted baseline to
`validate_prepare_roster`, then sends each of exactly 11 mutations through
that identical validator.  Static inspection and the selftest result
`roster_mutations=11` establish live rejection of:

1. old-block swap;
2. wrong old `character_index`;
3. wrong old-block character;
4. wrong nested record character;
5. wrong origin range;
6. wrong origin identity (with its digest recomputed, isolating the identity
   gate);
7. wrong declared origin digest;
8. packet swap;
9. wrong packet character;
10. wrong packet origin count;
11. wrong packet origin digest.

The production call census is one roster-validator call in real ingest; the
fixture has one accepted-baseline call and one loop call site for all 11 bad
objects.  There is no toy or fixture-only semantic validator.

## Preserved gates and bounded checks

- External-cache serial `py_compile`: PASS.
- Producer selftest: exit 0, `status=PASS`, `roster_mutations=11`,
  `input_binding_mutations=6`, and `blob_mutations=11`.
- Task673 regression: the live 18-entry local receipt, whole-manifest digest,
  fixed dimensions, and paired-lower-presentation gate passed unchanged.
- Task676 regression: a call-recording metadata pass still found exactly 13
  typed blob validations (one residual, four old lower, four old lifted, four
  packet), in the production path after roster validation.

No implementation, heavy replay, GHA, git, workflow, proof, or optional
hardening was performed.  F668-4 through F668-7 and the actual packed-row lead
scan remain pending and unjudged.

PASS_ROSTER_BINDING_SLICE
