# Luna Task753 — A0 endpoint hotspot v6

```text
RESULT=COMPLETE
REAL_GHA_RUN=NOT_RUN
A0=NOT_CLAIMED
FAKE=NOT_CLAIMED
IHARA=NOT_CLAIMED
verified=false
```

Created only the commissioned producer and this reply:

- `search/d972_r07_a0_fresh_precision2_endpoint_signature_v6.py`
- `sol/luna_reply_753_r07_a0_endpoint_hotspot_v6.md`

## Root cause and finite repair

Run `33813729918/1` (job `100841127478`, head
`c414c05eec660d9f88306ef4030bab4826dfc698`) reached the v5 zero-word
canary after the finite deletion setup and then stopped at the outer 45-minute
timeout.  The hotspot was redundant generic endpoint work: the producer
evaluated the empty word, recomputed every cached actor atom for each new
prefix, and directly replayed every prefix only to compare it with the
recurrence.

The v6 producer uses the finite monoid/cache repair fixed by
`sol/proof_r07_endpoint_signature_monoid_cache_v495.md` (3,937 bytes,
SHA-256 `fd3f5cf0195fe0e018aea37dc9db0c240cce6a051ba770af865627a70b5c88a2`).
The empty signature is built from the authenticated E3/E4 identities and
`delete(E4.identity)=E3.identity).  Four actor atoms
`(-2,-1,1,2)` are evaluated once and reused; every trie edge is obtained by
right multiplication.  The independent reached-seed endpoint gate remains a
single direct check per reached seed (at most 44), and direct-column,
precision-2 aggregation, candidate coefficients, buckets, lower-zero
conditions, dimensions, rho2 payload, and claim boundary are unchanged.
This is a monoid recurrence substitution, so the explored mathematical
candidate space is unchanged.

v5→v6 changes:

1. Removed `producer.coordinates(())` from the production preamble and
   replaced the trie root with the direct identity signature.
2. Added an exact four-entry atom cache and made `extend_signature` consume
   that cache.
3. Removed the all-prefix
   `trie[prefix] != signature(prefix,...)` generic replay.
4. Added flushed start/completion progress lines for atoms, reached-seed
   endpoints, direct-column calls, and precision-2 aggregation calls.
5. Raised only the producer schema/marker to v6; the accepted runtime
   profile, source pins, Task625/Task554/Task595 bindings, dimensions,
   lower-zero contract, rho2 payload, and claim flags remain unchanged.
6. Added bounded toy checks for direct empty identity, one evaluation per
   actor atom, and recurrence/direct equality on fixed short words.

## Source receipt

| path | bytes | LF | CR | final LF | SHA-256 |
|---|---:|---:|---:|:---:|---|
| `search/d972_r07_a0_fresh_precision2_endpoint_signature_v6.py` | 52114 | 859 | 0 | yes | `81265a0e198d0228bd10871c92e7f6944b8c4c48f0909d0002df49911e47e734` |

## Bounded checks

```text
python -m py_compile search/d972_r07_a0_fresh_precision2_endpoint_signature_v6.py
exit 0

python -B search/d972_r07_a0_fresh_precision2_endpoint_signature_v6.py --selftest
exit 0
{
  "actor_atom_generic_evaluations": 4,
  "empty_endpoint_generic_evaluations": 0,
  "full_prefix_generic_comparisons": 0,
  "identity_fixture_cases": 2,
  "recurrence_cases": 5,
  "fixture": "PASS"
}
```

The bounded selftest also retains the prior actor-order, inverse,
coefficient-two, source/profile, deletion-order, mutation, and heavy-builder
trap checks.  No real parent download, endpoint build, rho2 production,
workflow/GHA execution, or git operation was performed.

