# Luna reply 623 — fresh precision-two endpoint-signature consumer v2

Implemented only the four Task623 outputs. The producer authenticates the
packed Task601 manifest/receipts, reconstructs the selected exact leaf map
from the canonical source traversal, gates all eleven occurrence components,
coalesces only equal `(seed, complete_signature)` keys, and evaluates the
fresh precision-two target through the pinned Task565 arithmetic kernels.
The checker is a separate implementation: it imports neither producer,
Task565, nor the c2 floor helper, and contains independent affine,
truncated-polynomial, inverse, occurrence-order and receipt gates.

Pinned parent identities are Task554 `33677346616/1`, Task595
`33707397894/1`, and packed Task601 `33723160379/1`, head
`6e0f0488e0698713317cb4f9d18a7de5e81a2316`. Task601 producer/checker pins are
`cfd581f8a71176f9252555a94028a8482ede862ee3430098270109e52fa0d3ff` and
`09ee815345e9ad2cfd80799a5bf7daf4446cda0eb3d8bc79bd7b3d9c61fa86c8`.
The permitted arithmetic source is pinned to
`acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8`.

Bounded serial checks:

```text
python -B -m py_compile search/d972_r07_a0_fresh_precision2_endpoint_signature_v2.py search/check_d972_r07_a0_fresh_precision2_endpoint_signature_v2.py
=> exit 0
python -B search/d972_r07_a0_fresh_precision2_endpoint_signature_v2.py --selftest
=> fixture PASS; actor multiplication/inverse/coefficient-2 PASS; 11 components; endpoint ceiling 484; seed cache 10,644,832 bytes
python -B search/check_d972_r07_a0_fresh_precision2_endpoint_signature_v2.py --selftest
=> fixture PASS; independent mutation count 16; actor multiplication/inverse/coefficient-2 PASS; 11 components; endpoint ceiling 484
python -c "import yaml; yaml.safe_load(open('.github/workflows/d972-r07-a0-fresh-precision2-endpoint-v2.yml'))"
=> YAML_PASS
```

Resource boundary is `TASK623_SECONDS=2700`, `TASK623_MAX_RSS=7516192768`,
and a 12096-byte packed rho2 receipt only after all 32260 lower coordinates
vanish. No dense row-per-node/path allocation, grade-two owner, join/resume,
or membership decision is present. The workflow is inert (`if: false`) until
Task601 succeeds and Sol(max) releases it. Parent run 33723160379 was still
in progress, so no production route, residual, GHA, git, or result value was
claimed; readiness is `NOT_READY`, `verified=false`.

File identities:

```text
producer  12,692 bytes  228262c599d1c4b0f23aa09712280e49a2a3290e0948eff8fd9a84e6d2030b27
checker   11,095 bytes  220df4cab4704dd68629073f94d78db8f8fc5be94ea02ba49c38fa695ec05f36
workflow   7,399 bytes  (hash pinned by its own preflight)
```

`R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V2_NOT_READY`
