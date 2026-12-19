# Luna reply 157ah - arithmetic-key bridge audit

## Verdict

`FAIL-CLOSED / NO IMPLEMENTATION`: the accepted K9 and N_S4 material does
not provide a theorem-backed arithmetic-key bridge. No producer or checker
was written. The number 324, an index, or an aggregate target digest is not
used as a substitute for a membership criterion.

This is the shortest sound conclusion from the 157ae gap: the missing data
are typed arithmetic maps and common-field compatibility, not an
implementation detail.

## Audited evidence

The current D972 word/key artifact
`search/certs/d972_b4_word_key_artifact_v1_20260816.json` has SHA-256
`564A921BE8114BDEB963F679C121E8D9AA90E148C65E95E393874FCBA843E9F9`.
It contains 972 rows of width three and a target-key aggregate digest, but
no factor Kummer coordinates, arithmetic membership bit, typed Galois map, or
complete 324-member arithmetic subgroup list. Its digest authenticates the
finite ledger bytes only.

The semantic-M manifest
`search/d972_semantic_m_manifest_v1.json` (SHA-256
`7CBCEAC3353D266C31E4B9C986231143BD8A576C3E8120F84AFB9307F9042F8A`)
records the ambient finite facts

```
|M| = 1469664, |BQ| = 8817984, [BQ:M] = 6,
ker(rho_M) = ker(rho_K9) intersection ker(rho_NS4).
```

These do not define the arithmetic image A_ar, the quotient X/A_ar, or a
per-key arithmetic membership test. In particular, the index-6 ambient
quotient cannot be relabeled as the desired index-3 arithmetic quotient.

The dedicated audit `search/a_ar_membership_audit_v1.py` (SHA-256
`CE8A3FF37E457F0459269851189EF7404F1BFA304183FD3E58591CD43E5F0E8F`) and receipt
`search/certs/a_ar_membership_audit_v1_20260816.json` report
`BLOCKED_UNKNOWN`. The missing typed map is

```
a_M = PR_M o Ih : G_Q -> GT(M)
```

with marking, image subgroup, field-kernel/Galois data, and row-level
membership witness. The receipt SHA-256 is
`70CE07610E28C3CCCEBA703FC88A0A4DEA55B6C3E2D0F06DB73406054CFED212`.
The audit also records that the referenced v2 word-key artifact is absent;
the v1 artifact does not repair that contract gap.

### K9 factor

`docs/notes/r1_k9_bridge_v1.md` (SHA-256
`E6D020A451BFBE5B2A4F6BE566F3EC617F6DE8F2D9A85571D78E2617B8C3C6B2`) gives
the candidate coordinate

```
Theta_9: GT(K^(9)) ~= Aff(Z/9) x C2,
(t, chi mod 9; chi mod 4),
t(gh) = t(g) + chi(g)t(h) mod 9.
```

It gives the conditional shape `|A_9| = 12*d_9`, where
`d_9 = |A_9 intersection Z/9|` is in `{1,3,9}`, with a Kummer
interpretation involving `[u_9^(-1)]_18`. The arithmetic pro-3
factorization, translation normalization, and value/fullness of `d_9` are
left open. The supplemental file
`docs/notes/k9_kummer_supp_v1.md` has SHA-256
`1AD1B7707F14B5757AF9A546239ACF3F46051C1597C9806E596D48DE7E631DE4` and
does not close those gaps. The finite sigma receipt
`search/certs/k9_sigma_realization_v2_20260813.json` has SHA-256
`BD0F36B0CB1E071DAFFF7DB69BD2BD9B6FE077476FC5136939153B28D80E8C67` and
explicitly carries no arithmetic verdict.

Thus `Theta_9` is not an authenticated function on canonical D972 keys and
cannot supply a normalized mod-3 value per key.

### N_S4 factor

The finite receipt `search/certs/s4_settled54_v2_20260812.json` has SHA-256
`6975C6863FDA385F7F95E873094D85613C1A36047A069485078EEE5011C7DF38`.
It enumerates 54 finite N_S4 shadows and finite kernel facts, not an
arithmetic G_Q-image coordinate on D972 keys.

`docs/notes/s4_recon_device_v1.md` has SHA-256
`A5B9ABCDE2E3A5A21F6B93BA0957BFB798177F74B9DC8B3DE34E5D606D0C33DA`, and
`docs/notes/surj_s4_v2.md` has SHA-256
`62FE30C88368FE05CDE42CB2ED804265F94F0D57DECA822CC62D3035C2082AB8`.
They describe a conditional coordinate with
`d_S4 = |A_S4 intersection Z/9|` and a Kummer expression involving
`[u_S4^(-1)]_9`, but leave the geometric/arithmetic identification
`u_0 = u_S4`, normalization, and the full-pullback complex-conjugation
argument open. The closure comparison
`docs/notes/c1prime_s4_p5prime_closure_v2.md` (SHA-256
`3CE5F53923C63C20DE95C5F5D36377457918AB5A7AA5EBB277DE09A76E764BFC`)
remains a theorem candidate. The finite isolation discussion
`docs/notes/iso_s4_paper_side_v1.md` (SHA-256
`E1A4DA1AFDABFB1A4AC3DA74B3E33195D00585E1BBF4A605DC8406913A6AFF5A`)
does not turn finite shadows into an arithmetic image.

There is therefore no exact normalized `phi_S4` from a canonical D972 key
to compare with a K9 coordinate.

## Missing bridge

No inspected file supplies both maps

```
phi_9, phi_S4 : canonical_D972_key -> common typed coordinate group
```

or a proved relation such as `phi_9(k) = phi_S4(k) mod 3`. The missing
statement must include marking and normalization, not merely finite factor
orders. It must prove both directions:

1. every arithmetic image of `a_M = PR_M o Ih` satisfies the relation; and
2. every canonical key satisfying it is in the arithmetic image, by an
   accepted compositum/common-field theorem and compatible reductions.

Without (2), a 324-row filter is only a candidate. Without (1), it need not
contain the arithmetic image. The global proof ledger records the same
limitation: finite scalar/cardinality agreement does not prove that all
profinite GT images are represented. See
`sol/luna_reply_152_b4_global_proof_v1.md` (SHA-256
`2401D9F82CE6E8417A8A85EB10F7BABA76E1317913D8B1DAA2D234D37C61E726`).

## Minimum theorem/data contract to resume

This is an implementation-ready contract, intentionally not implemented
until its fields are supplied and proved:

```json
{
  "schema": "d972-arithmetic-key-bridge/v1",
  "source_producer_sha256": "...",
  "word_artifact_sha256": "...",
  "target_key_digest": "...",
  "typed_map": {
    "source": "G_Q",
    "target": "GT(M)",
    "definition": "a_M = PR_M o Ih",
    "marking_digest": "...",
    "image_subgroup": "A_ar",
    "field_kernel_digest": "...",
    "common_field_theorem_digest": "..."
  },
  "k9": {
    "coordinate_definition": "...",
    "normalization_digest": "...",
    "per_key_coordinate_digest": "...",
    "image_order": "..."
  },
  "ns4": {
    "coordinate_definition": "...",
    "normalization_digest": "...",
    "per_key_coordinate_digest": "...",
    "image_order": "..."
  },
  "bridge": {
    "relation": "...",
    "arithmetic_implies_relation_theorem": "...",
    "relation_implies_arithmetic_theorem": "...",
    "reduction_compatibility_digest": "..."
  },
  "membership": {
    "sorted_324_keys": "...",
    "membership_digest": "...",
    "closure_order": 324,
    "normality_or_core_certificate": "...",
    "coset_action_certificate": "..."
  }
}
```

The two per-key coordinate digests must be independently recomputable from
canonical keys; a producer-exported digest alone is insufficient. The
checker must reconstruct the relation, closure/order, membership, and the
normal/core/coset claim. If normality is proved, an index-3 quotient may be
recorded as a C3 action; otherwise retain the actual core/action and do not
infer normality from index alone.

## Files, tests, and scope

Only this reply file was added. No producer/checker implementation was
authorized after the bridge failed closed. Read-only Python/schema
inspection confirmed the artifact shapes and audit flags. No local GAP,
Git, push, or GHA was run, and no existing artifact was modified.

For context, finite semantic-M calibration remains finite only:
`sol/luna_reply_152_semantic_m_bq_v1.md` (SHA-256
`A3E40E4625A29DA0BDC1FBDB730A9C1781BEFB30D8C7A428C85163D9854088E4`). The
independent arithmetic reset remains fail-closed:
`sol/luna_reply_157t_arithmetic_reset_game.md` (SHA-256
`300DF633AA8F020E758BD7D2B4D470E00CF39F2A7B9C8CFCA1421389D7C53279`).
The claims ledger consulted for scope is
`provenance/CLAIMS.md` (SHA-256
`7892806ECB0D0B152770028353A08F79B87A318014952BF9BFD0F9DED3341A28`).
