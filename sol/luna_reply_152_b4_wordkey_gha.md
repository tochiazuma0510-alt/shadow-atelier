# Luna reply 152 — B4 word/key artifact GHA handoff

Status: `CROSSCHECKED_ARTIFACT_PINNED`; the producer receipt and independent
checker now agree on all 972 exact word/key rows.

Versioned inputs:

- `search/d972_b4_word_key_artifact_v1.g`
- `search/check_d972_b4_word_key_artifact_v1.py`

The producer now accepts a GAP-global output override, so the generic
`gap-run.yml` preamble can direct the receipt into an uploaded directory. The
At the initial handoff the workflow was unchanged; the later opt-in P2
package repair is recorded below.

Exact `workflow_dispatch` inputs:

```text
script: search/d972_b4_word_key_artifact_v1.g
preamble: D972_B4_WORD_KEY_OUTPUT := "ci/out/d972_b4_word_key_artifact_v1.json";;
out_dir: ci/out
timeout_min: 60
```

The run must expose `B4_WORD_KEY_BASE_PASS count=972` and
`B4_WORD_KEY_ARTIFACT_PASS count=972 digest=<sha256>`. After downloading the
artifact, run:

```text
python -B search/check_d972_b4_word_key_artifact_v1.py ci/out/d972_b4_word_key_artifact_v1.json
```

Expected checker status is `PASS_UNPINNED` until the GAP receipt and this
independent reconstruction agree. The checker hard-gates the frozen tuple
digest `32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91`,
rebuilds the explicit 27+9 compact generators, evaluates each signed F2 word,
and checks all 972 `[m,key,word]` rows. Only after that comparison may the
artifact SHA be placed in the checker pin.

Local gates completed:

```text
python -B -m py_compile search/check_d972_b4_word_key_artifact_v1.py
python -B search/check_d972_b4_word_key_artifact_v1.py
WORD_KEY_CHECKER_SELFTEST_PASS
```

The selftest includes a forged-972-row tamper rejection. The compact
generator one-line digest is
`3fb0f58e9a6905eb527d43e0d3937f187413efa02cf3259ee0d143ea12c9a0c0`.

The relator pin `12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e`
is canonical compact JSON-array SHA. GAP's diagnostic `String` SHA
`28fd032503ce7cdef186592ceeb959f40253644ebc12006ff98b300cdf7a67f` is a
different serialization (pretty-printer spaces/delimiters), so it is not the
checker pin.

Local producer attempt on 2026-08-16: single PID 19228, external timeout 900 s;
it remained at `B4_WORD_KEY_BASE_BEGIN`, generated no receipt, and was stopped
after timeout. This is `UNKNOWN/timeout`, not an artifact result.

Additional fail-closed repair: `search/check_d972_b4_finite_image_v2.py` now
requires the archived file
`search/certs/d972_b4_word_key_artifact_v1_20260816.json`, verifies its actual
canonical rows digest, and compares the exact `(target_key,signed_word)` set
for all 972 roof rows (or the witness pair) before any terminal status. The
artifact digest constant remains empty until an independent producer/checker
agreement supplies it. Both finite-checker and word-key-checker selftests pass.

The additional finite-checker gate also requires the archived artifact's
`count=972` and `source_target_key_digest` to equal the frozen target digest,
and validates the three-field key shape before forming `(key,word)` pairs.
This is still fail-closed because no archive or pin has been installed.
The word-key checker now applies the same schema/count/source-target metadata
gates before independently rebuilding all rows.

Run audit: GHA `31915040203`/job `95085522791` was the unrelated lowindex
script, not this producer; it stopped at `search/d972_b4_lowindex_v1.g:169`
(`a` unbound), and emitted no word-key artifact. The earlier word-key
dispatch had its preamble quote characters stripped in `driver.g`; verify the
uploaded `driver.g` contains the literal GAP string assignment before treating
any run as a producer run. No canonical artifact digest is available yet.

New shortest producer route (versioned, no lowindex overlap):
`search/d972_b4_word_key_artifact_v2.g`. It retains the exact
`D972ScanCalibrationBase` 972 rows and marked `F2 -> compactPure` epi gate,
then builds one parent-pointer Cayley dictionary on
`[x,x^-1,y,y^-1]`. Each state stores only its parent id and signed step;
the 972 target rows (whose `row.f` is full 20520-point data) are first mapped
through a separately gated marked full↔compact bijection, then recovered by
compact dictionary lookup and chain reversal, with both direct compact
evaluation and marked-epi round-trip gates. It
avoids 972 independent `PreImagesRepresentative` calls while requiring the
same full compactPure coverage gate (`1,469,664` states).
The producer also hard-gates and emits the frozen tuple SHA
`32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91`.

Suggested single GHA/local run inputs (do not run concurrently with another
GAP process):

```text
script: search/d972_b4_word_key_artifact_v2.g
preamble: D972_B4_WORD_KEY_OUTPUT := "ci/out/d972_b4_word_key_artifact_v2.json";;
out_dir: ci/out
timeout_min: 60
```

Expected markers are `B4_WORD_KEY_V2_BFS_PASS states=1469664` and
`B4_WORD_KEY_V2_ARTIFACT_PASS count=972 digest=<sha256>`. The BFS performs
about 5.9 million dictionary probes; the parent-pointer representation is
substantially smaller than retaining a word list for every state. The exact
runtime remains environment-dependent (plan for roughly 10--30 minutes on
the GAP runner); timeout remains UNKNOWN, never a terminal result.

## GHA artifact audit and identity-word serializer repair

GHA run `31917195213` produced 972 rows with tuple digest
`32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91` and
target digest
`9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62`.
The producer's row digest was
`12675f6f5223806cab1af4b7e08386122b5013bdbda0b7490359992082b85929`, but
rows 0 and 891 serialized the identity word `[]` as the JSON string `""`.
The independent checker rejected this schema/type mismatch, as it must; no
artifact pin or terminal status was issued.

The fail-closed serializer fix is now in:

```text
search/d972_b4_lowindex_v1.g                 B4LIJson [] gate
search/d972_b4_pquotient_v1.g                P2Json [] gate
search/d972_b4_kbmag_v1.g                    D972KBJson [] gate
search/check_d972_b4_json_serializer_v1.g    independent GAP selftest
```

The GAP selftest output is `B4_JSON_SERIALIZER_SELFTEST_PASS`. The word-key
Python checker accepts an empty signed word and retains its tamper gates;
`WORD_KEY_CHECKER_SELFTEST_PASS` and `py_compile` pass. A temporary local
copy of the old receipt with only rows 0 and 891 changed to `[]` passed
independently as `PASS_UNPINNED` with prospective rows digest
`283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930`.
That transformed copy is not a canonical artifact and is not pinned; a fresh
GHA producer run must regenerate it.

The opt-in `gap-run.yml` P2 path is also fail-closed: it no longer requests
the unavailable apt `gap-anupq`; it installs only apt `gap-smallgrp` and
`gap-autpgrp`, downloads the official ANUPQ v3.3.3 release with pinned SHA256
`6a1b25ddcdb05abd933911f8e0e718b195d24b502e5d098d4b431db5f371ffc2`, builds
under `/tmp/gaproot/pkg` against the GAP 4.16.0 root, adds the package root to
GAP's search path, gates `LoadPackage("smallgrp")`, `LoadPackage("autpgrp")`,
and `LoadPackage("anupq")`, and invokes GAP with `--quitonbreak` plus
`pipefail`. YAML parse and `git diff --check` pass; no workflow dispatch or
commit was performed by this lane.

## Corrected artifact and pin

GHA run `31917520222` regenerated the receipt after the serializer fix. The
independent checker returned `PASS_UNPINNED` before pinning and then `PASS`
after the exact rows digest was bound:

```text
artifact rows SHA256: 283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930
artifact file SHA256: 564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
relator artifact file SHA256: e020f40187f89995d5cc6f71a4cbbb74d94e12cec02807d2ed6948605cdfc3d5
empty-word rows: 0, 891 (both JSON arrays [])
```

The exact archive is now
`search/certs/d972_b4_word_key_artifact_v1_20260816.json`. Both
`search/check_d972_b4_word_key_artifact_v1.py` and
`search/check_d972_b4_finite_image_v2.py` pin the same rows digest and verify
the archived bytes/rows before accepting any terminal witness. The archive
contains 972 rows, frozen tuple digest
`32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91`, and
source target digest
`9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62`.

Post-pin gates: `WORD_KEY_CHECKER_SELFTEST_PASS`,
`FINITE_CHECKER_SELFTEST_PASS`, `B4_JSON_SERIALIZER_SELFTEST_PASS`,
`py_compile`, YAML parse, and `git diff --check` all pass. No commit or
workflow dispatch was performed by this lane.
