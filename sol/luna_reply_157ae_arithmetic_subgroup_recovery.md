# Luna reply 157ae — authenticated arithmetic subgroup recovery audit

## Verdict

**FAIL-CLOSED / option 3: the irreducible arithmetic comparison datum is missing.**

There is no authenticated 324-element arithmetic subgroup of the current 972 roof, no explicit arithmetic generator/list bound to the canonical D972 keys, and no lossless row-by-row arithmetic membership map. The integer `324` must not be used as a membership classifier. This audit makes no A/B conclusion.

## What is authenticated

The frozen word/key artifact `search/certs/d972_b4_word_key_artifact_v1_20260816.json` has schema `d972-b4-word-key-artifact/v1`, 972 rows of width three, and the byte-level fields `source_target_key_digest`, `frozen_tuple_sha256`, and `canonical_bytes_sha256`. It has no arithmetic, image-subgroup, or membership field. The semantic bridge describes these rows as a finite-window calibration ledger, not a cofinal arithmetic/Galois enumeration (`sol/luna_reply_152_b4_semantic_bridge.md:191-225`). Its frozen target-key digest is `9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62`.

The semantic-M manifest fixes finite model data:

- `M = K^(9) intersection N_S4`, order `1469664`, degree 36;
- `BQ` order `8817984`, pure-kernel order `1469664`, and an ambient S3 quotient of order 6 (`search/d972_semantic_m_manifest_v1.json:16-33`);
- Artin bridge words and finite projection/centrality requirements (`:4-14`, `sol/luna_reply_152_semantic_m_bq_v1.md:11-35`).

These are finite subgroup/presentation assertions. They do not define the typed arithmetic map

```text
a_M = PR_M o Ih : G_Q -> GT(M)
```

or its image `A_ar = image(a_M)`, and the semantic manifest contains no arithmetic image list or row membership map. The semantic-M reply also records that the raw finite marker had not been emitted as a GHA receipt and that terminal A remained blocked (`sol/luna_reply_152_semantic_m_bq_v1.md:76-80`).

## Direct audit evidence for the missing bridge

The dedicated arithmetic-membership audit explicitly requires the source, target, map definition, image subgroup, complete row assignment/subgroup, and field-kernel/Galois data (`search/a_ar_membership_audit_v1.py:152-161`). It then sets `typed_arithmetic_map_present`, `complete_A_ar_list_present`, and `outside_A_ar_witness_present` to false and records status `BLOCKED_UNKNOWN` (`:167-183`). Its precise missing items are:

```text
a_M = PR_M o Ih : G_Q -> GT(M), with its marking, image subgroup A_ar,
and a complete row-level membership witness
compatible rho_9/rho_S4 maps and common-field/compositum data
```

(`search/a_ar_membership_audit_v1.py:194-205`). The resulting frozen audit receipt agrees: `typed_arithmetic_map_present=false`, `complete_A_ar_list_present=false`, `outside_A_ar_witness_present=false`, and `status=BLOCKED_UNKNOWN`.

There is also an artifact-contract mismatch recorded by that audit: the pinned producer is `search/d972_b4_word_key_artifact_v2.g`, while its required JSON `search/certs/d972_b4_word_key_artifact_v2.json` is absent (`search/a_ar_membership_audit_v1.py:39-42,147-149`). This is an additional fail-closed data gap, not evidence for arithmetic membership.

## K3/A5 materials do not bridge to D972

The accepted K3 record concerns the separate target `GT(K^(3)) ~= S3 x C2` with 12 arithmetic/genuine elements (`provenance/CLAIMS.md:40`; see also `sol/sol_reply_28_k3delta.md:18-32`). The accepted A5 record concerns the separate target `GT(N_A) ~= F20` with 20 arithmetic elements under its stated hypotheses (`provenance/CLAIMS.md:42`; `sol/sol_reply_17_a5_audit.md:13,165-166,535-563`). Neither record supplies a homomorphism to `GT(M)`, a marking-compatible embedding into the current D972 canonical keys, or 324 D972 row labels. They therefore cannot serve as an arithmetic generator/list for this roof.

The independent R3 audit makes the same distinction: finite census/group data cannot exclude graph-type subgroups; the exclusion requires an arithmetic input such as the arithmetical complex-conjugation statement (`docs/notes/r3_cards_audit_v1.md:118-120,192-195`).

## Normality, core, and the C3/S3 question

The manifest's `M_normal_in_PB3=true` and `M_B3_stable=true` are statements about the ambient finite kernel/presentation (`search/d972_semantic_m_manifest_v1.json:29-33`). They do **not** establish normality of the arithmetic image `A_ar <= X`, where `X` is the 972-element roof shadow group. Likewise, `BQ/M ~= S3` is an ambient quotient statement, not the coset action `X/A_ar`.

Consequently the core and coset action cannot presently be audited. If a future authenticated `|A_ar|=324` list and closure proof are supplied, then `[X:A_ar]=3`; normality would give `X/A_ar ~= C3`, while a nonnormal index-3 subgroup would have faithful coset action with image `S3`. Both branches remain open because the subgroup itself is not supplied. The frozen semantic fields `arithmetic_count=324`, `outside_count=648`, and `index3_dichotomy=true` are premises/digest-bound semantics, not a proof of this dichotomy.

## Exact irreducible repair required

To close this lane, supply one of the following authenticated bridges:

1. a marking-compatible typed map `a_M` and its arithmetic image, together with a canonical-key list of all image rows, generator provenance, exact subgroup closure/order, and independent row membership digest; or
2. compatible typed `rho_9` and `rho_S4` maps, their common-field/compositum comparison and reduction maps into `GT(M)`, plus the induced lossless membership bridge to the same D972 target-key serialization.

Finite order markers, the 972 target digest, the K3/A5 arithmetic theorems, or cardinalities 324/648 alone do not supply this comparison theorem/data. Until it is present, arithmetic membership, normality/core, and C3/S3 coset classification must remain `UNKNOWN`.

## Relevant SHA-256

```text
provenance/CLAIMS.md                                      7892806ECB0D0B152770028353A08F79B87A318014952BF9BFD0F9DED3341A28
search/d972_semantic_m_manifest_v1.json                  7CBCEAC3353D266C31E4B9C986231143BD8A576C3E8120F84AFB9307F9042F8A
search/check_d972_semantic_m_v1.py                       E71FFF79AF4301FAA6AB230A2C9C96BD1FB00DE7E37196AB06D36218DF2C4330
search/certs/d972_b4_word_key_artifact_v1_20260816.json 564A921BE8114BDEB963F679C121E8D9AA90E148C65E95E393874FCBA843E9F9
search/a_ar_membership_audit_v1.py                       CE8A3FF37E457F0459269851189EF7404F1BFA304183FD3E58591CD43E5F0E8F
search/certs/a_ar_membership_audit_v1_20260816.json      70CE07610E28C3CCCEBA703FC88A0A4DEA55B6C3E2D0F06DB73406054CFED212
sol/luna_reply_152_semantic_m_bq_v1.md                   A3E40E4625A29DA0BDC1FBDB730A9C1781BEFB30D8C7A428C85163D9854088E4
sol/luna_reply_152_b4_global_proof_v1.md                 2401D9F82CE6E8417A8A85EB10F7BABA76E1317913D8B1DAA2D234D37C61E726
sol/luna_reply_157t_arithmetic_reset_game.md             300DF633AA8F020E758BD7D2B4D470E00CF39F2A7B9C8CFCA1421389D7C53279
docs/notes/r3_cards_audit_v1.md                          925B34D13E94EB582E7504B8F41CF58F7B439DC529091699084A8FDD083616F5
```

No implementation, local GAP, Git, push, or GHA action was performed.
