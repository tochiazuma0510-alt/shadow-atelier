# M-ARITY Phase A — implementation report

Status: Phase A assets are implemented and the no-GAP selftests pass. No local GAP run, workflow edit, workflow dispatch, or git operation was performed.

## Implemented scope

1. `search/certs/d972_b4_marity_reduction_maps_v1.json` freezes the four canonical strand-forgetting maps PB4 -> PB3. The source generator order is `(x12,x13,x14,x23,x24,x34)` and the target order is `(y12,y13,y23)`. Signed words use JSON lists, so the empty word is `[]`, never `""`.

   The rows are:

   - `p1 = [[],[],[],[1],[2],[3]]`
   - `p2 = [[],[1],[2],[],[],[3]]`
   - `p3 = [[1],[],[2],[],[3],[]]`
   - `p4 = [[1],[2],[],[3],[],[]]`

   The frozen map-table digest is `31c1aa38eae32035c806e5fe5a422048fe6fca36e55c0314d7510fd3087deb6d` (canonical JSON of `maps`, sorted keys and compact separators). The canonical references are `docs/notes/b4_direct_adjudication_feasibility_v1_2.md:65-76` and `docs/notes/b4_theorem_check_v1.md:41-80`; the artifact also records the three conjugation identities.

2. `search/check_d972_b4_marity_reduction_maps_v1.py` is an independent Python checker. It checks the exact schema, labels, rows, identities, list typing, and digest, and rejects mutations of both the empty word and a signed word. It does not import GAP or a producer helper.

3. `search/probe/wac_v1/d972_b4_marity_m_export_v1.g` is the versioned GAP producer. It reuses only the canonical `MakeGn(9)` and GF(8) S4 construction, creates the 27+9 block sum `(XM,YM)`, checks the existing anchors `|K^(9)|=2916`, `|N_S4|=504`, `|M|=1469664`, and `M_ord=18`, replays the B3 braid relator in all three maps, and writes lossless permutation images, markings, orders, relator results, and the named common-source kernel identity.

4. `search/check_d972_b4_marity_m_export_v1.py` is a helper-independent checker for the generated exporter artifact. It independently checks permutation bijectivity, exact 27+9 block concatenation, component/diagonal order anchors, the named-intersection proof fields, and the phase boundary. It rejects `B4_stable=true` and rejects omission of the missing-dependency markers.

The exporter intentionally does not claim a PB4-stable object. Its output contains `"B4_stable":false`, `"pb4_pc_presentation":"MISSING"`, and `"full_972_fibers":"MISSING"`. It therefore cannot be consumed as a 972-fiber proof certificate.

## No-GAP checks performed

```text
python search/check_d972_b4_marity_reduction_maps_v1.py --selftest
D972_B4_MARITY_REDUCTION_MAPS_V1_SELFTEST_PASS

python search/check_d972_b4_marity_reduction_maps_v1.py --check search/certs/d972_b4_marity_reduction_maps_v1.json
D972_B4_MARITY_REDUCTION_MAPS_V1_CHECK_PASS

python search/check_d972_b4_marity_m_export_v1.py --selftest
D972_B4_MARITY_M_EXPORT_V1_SELFTEST_PASS
```

The ordinary map-artifact check was also run successfully during implementation. The GAP producer itself was not run locally by instruction.

## Exact generic `gap-run.yml` recipe (not dispatched here)

From the repository root, after the versioned files are available on the desired commit:

```text
gh workflow run gap-run.yml --ref <commit-sha> \
  -f script=search/probe/wac_v1/d972_b4_marity_m_export_v1.g \
  -f preamble='D972_B4_MARITY_OUTPUT:="ci/out/d972_b4_marity_m_export_v1.json";;' \
  -f out_dir=ci/out -f timeout_min=60 -f with_pquot_packages=false
```

The generic workflow installs GAP 4.16.0, creates `ci/out`, reads the script, and uploads artifact `gap-run-out`. The producer's optional script selftest can be checked at the workflow boundary with:

```text
gh workflow run gap-run.yml --ref <commit-sha> \
  -f script=search/probe/wac_v1/d972_b4_marity_m_export_v1.g \
  -f preamble='D972_B4_MARITY_SELFTEST:=true;;' \
  -f out_dir=ci/out -f timeout_min=10 -f with_pquot_packages=false
```

After downloading the producer artifact, the independent check is:

```text
python search/check_d972_b4_marity_m_export_v1.py --check ci/out/d972_b4_marity_m_export_v1.json
```

## Exact remaining dependency

Phase A supplies the recoverable PB4 -> PB3 strand maps and a lossless PB3/M producer. It does not supply the missing `PB4` exponent-7 `7^41` lossless PC presentation, its marked generator images, or the typed reduction-fiber enumeration from the correct `C_M = C_{PB3}(M)` target into `M`. Consequently, the full 972 target fibers remain `UNKNOWN` and no receipt-shaped artifact from this phase may be interpreted as a typed B4 proof.

## File hashes (SHA-256)

```text
search/certs/d972_b4_marity_reduction_maps_v1.json
6bab29852ec35210abe7bfc46e68c5457abc76653af3778921a71be8256dbfc2

search/check_d972_b4_marity_reduction_maps_v1.py
eb87e9d42ecde979b82a31beec8fdede3a221a55d4881f8a71dbaffc2a7a032

search/probe/wac_v1/d972_b4_marity_m_export_v1.g
7b49c837603606dbc4b49bd3c72413a8d3a403dc6001e7c5fb95926a09c02ed2

search/check_d972_b4_marity_m_export_v1.py
44aa1dbf57cd98d62430789d630824c1d000f8dfd68e492493d9ee195490e4c9
```
