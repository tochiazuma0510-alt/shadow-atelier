# Luna reply 152 — B4 pure-2 quotient lane

## Scope and guard

Audited `search/d972_b4_universal_v2.g`, `%TEMP%\luna_b4_lowindex.g`,
`search/check_d972_b4_finite_image_v2.py`, the finite-image precursor, and
the ANUPQ `PQuotient`/`SetupFile` procedures. The local word-key producer has
held GAP PID 19228 since 08:23 JST; no substantive local GAP run was started
after confirming this. The only accidental concurrent invocation was a
5-second bound probe (`%TEMP%\luna_b4_p2_probe.g`) which printed
`true false` (`PQuotient` bound, `Pq` unbound) and performed no group
construction or roof evaluation. Repository changes are limited to this
reply file; the runner remains in `%TEMP%\luna_b4_p2quotient_v1.g`.

## Static audit findings

The frozen construction reaches the intended presentation without drift:

```text
pure order       1469664
pure fp          2 generators, 28 relators
K(0,5)           18 relators, rho bad = 0
rho^5            true on K(0,5)
rho orbit        140 marked relators
U_M              158 relators, U_ab = [2,2,2,2,2]
```

The earlier class-2 attempt used
`PQuotient(Ufp,2,2,16,"combinatorial")` and died with
`Collector not large enough...class 1`. This is an API/resource error, not a
mathematical result. GAP's local implementation confirms the signature
`PQuotient(G,p,class[,initial_generator_count][,collector])`; the fourth
argument `16` is only the initial collector capacity. Use a large capacity
and the `:noninteractive` option, e.g.
`PQuotient(Ufp,2,c,4096,"combinatorial":noninteractive)`. If capacity still
fails, the call returns `fail` and must be recorded as UNKNOWN, never as a
quotient nonexistence result.

## Prepared runner / GHA handoff

`%TEMP%\luna_b4_p2quotient_v1.g` reconstructs U_M, rebuilds the exact 972
compact rows, and loops p=2 p-central classes 1 through 5. For each returned
quotient it checks all 158 relators, rho^5, then evaluates every roof in the
order rho^4,...,rho^0. It stops printing at the first native-group defect.
Recommended isolated-run timeout: 30 minutes (the low-index 197-subgroup
run took about 5 minutes on this host; p=2 class growth is unbounded a priori).
Only one GAP process may run at a time.

The eventual versioned worker should emit one JSON receipt per `(prime,class)`
with at least:

```text
schema = d972-b4-pquotient/v1
status = DEFECT | ALLPASS | UNKNOWN_RESOURCE | ERROR
prime = 2; class_bound = c; quotient_order
six_generator_images (lossless permutation arrays, if DEFECT)
rho_words (six signed free words)
all_relators (158 signed words) and relator_bools (158 true/false)
rho5 = true/false
roof_count = 972; first_fail_index; first_fail_word; defect
target_key/index and source command digest
```

For a defect, convert the finite pc image to permutation images before handing
it to `search/check_d972_b4_finite_image_v2.py`; native pc element printouts
alone are not accepted by that checker. Pin the exact relator/target-key
digests required by the checker. Any all-pass quotient is finite-image
evidence only and remains `UNKNOWN`; a single nonidentity defect is a sound
candidate only after the independent checker accepts the complete receipt.

Initial temporary-runner SHA-256 (superseded by the repository runner below):
`07E7939497A2D7630E277B58ABEC1A77A9DBF46D679F92257BA4EAACD226B657`.

## Current result

No p=2 quotient or roof defect has been obtained in this lane. The proper
status is **UNKNOWN (local GAP occupied; runner prepared, not executed)**.

## Repository handoff (static only)

Added `[search/d972_b4_pquotient_v1.g](/C:/Users/81905/Desktop/shadow-atelier/search/d972_b4_pquotient_v1.g)` (current SHA-256
`67CDE449BD87659FEBD94CF594954B3F179B69D63541B33596410E7A856F7644`).
It is repository-relative and writes only
`ci/out/d972_b4_pquotient_v1.json` after printing the final
`P2_ARTIFACT_WRITTEN` gate. A GAP error or timeout before that marker leaves
the JSON absent and the run explicitly incomplete.

The static runner contract now includes:

- p=2 `PQuotient(Ufp,2,class,4096,"combinatorial":noninteractive)` for
  classes 1..5, retaining `UNKNOWN_RESOURCE` per class;
- direct `GQuotients(...:findall:=true)` scans for `SmallGroup(8,4)` (Q8),
  `SmallGroup(8,3)` (D8), and every SmallGroup of order 16, with IdGroup,
  order, epi position, all-relator count, rho^5, and 972-roof failure count;
- exact 158 relator words, rho words, 972 target keys/roof words, frozen
  relator and target-key digests, and a nested checker-schema defect receipt
  containing six permutation images and witness data.

The generic `gap-run.yml` can invoke the script with `script:
search/d972_b4_pquotient_v1.g`, `out_dir: ci/out`, and a 30-minute timeout.
Only the package/source-pin selftest was executed locally; full syntax/runtime
construction remains to be exercised by the isolated GHA run.

Static checks: 290 lines / 12,295 bytes; no `%TEMP%` or temp worker source
references; required `PQuotient`, Q8/D8, order-16, `GQuotients`, and final
artifact-marker strings are present. No workflow, commit, push, or dispatch
was executed; the workflow file itself was updated per the follow-up runtime
contract, with no commit, push, or dispatch.

## GHA runtime contract audit/update

Per the follow-up authorization, `.github/workflows/gap-run.yml` now has an
opt-in boolean input `with_pquot_packages` (default `false`). Only when true
does it run `apt-get` for `gap gap-smallgrp gap-anupq` and append the optional
roots via GAP's explicit `-l` argument; the normal run path is unchanged.
The Run step now uses `set -euo pipefail`, validates repository-relative
script/output paths, passes script/preamble through environment variables
(avoiding shell-quote interpolation), and uploads the complete `ci/out/`
directory so `d972_b4_pquotient_v1.json` is retained. YAML parsed successfully
with all five inputs present.

The p=2 script now explicitly requires and reports
`LoadPackage("smallgrp")` and `LoadPackage("anupq")` before construction;
missing packages fail closed with no final artifact marker.

Pre-correction workflow SHA-256:
`341294F55CAC115C07E1F2BAD6F1AF1AF54E5199A2A4B50245CCD7085DEF20EB`.
YAML parsing and input/step-shape checks pass. A native `bash`/`actionlint`
binary is unavailable on this Windows host, so shell syntax was audited
statically; no GHA dispatch was performed.

## Final preflight amendment (2026-08-16)

The repository runner now has the following final SHA-256 values:

```text
search/d972_b4_pquotient_v1.g
67cde449bd87659febd94cf594954b3f179b69d63541b33596410e7a856f7644

search/d972_dovetail_worker_v1.g (pinned input)
323d18de4fadcf4561222995f5b6590bb560cd617048d2e9b54049ae3eea9efd

.github/workflows/gap-run.yml
341294f55cac115c07e1f2bad6f1af1af54e5199a2a4b50245ccd7085def20eb
```

The runner emits its own source hash in
the JSON and rejects a changed worker-source hash before construction. A
lightweight GAP selftest was run after confirming no competing GAP process:

```text
P2_PACKAGES_PASS smallgrp=true anupq=true
P2_SELFTEST_PASS source_sha256=67cde449bd87659febd94cf594954b3f179b69d63541b33596410e7a856f7644 worker_sha256=323d18de4fadcf4561222995f5b6590bb560cd617048d2e9b54049ae3eea9efd
```

This selftest exercises both explicit package gates and source pinning, then
exits before `D972BuildBase`, `GQuotients`, or `PQuotient`; it is not evidence
about any finite quotient. The full p=2 result therefore remains **UNKNOWN**
until an isolated GHA run completes and emits the final marker plus JSON.

Exact repository file list for the parent to stage (no commit/push/dispatch
was performed here):

```text
.github/workflows/gap-run.yml
search/d972_b4_pquotient_v1.g
sol/luna_reply_152_b4_p2quotient.md
```

The temporary selftest driver is outside the repository and is not part of
that list. Recommended `workflow_dispatch` values are:

```text
script              = search/d972_b4_pquotient_v1.g
preamble            = <empty>                 # full run
out_dir             = ci/out
timeout_min         = 60                      # 10 for selftest only
with_pquot_packages = true                    # required for full p=2 run
```

For the package/source preflight only, use the same values with
`preamble=D972_P2_SELFTEST:=true;;`, `timeout_min=10`, and
`with_pquot_packages=true`. The workflow default remains
`with_pquot_packages=false`; ordinary existing runs therefore do not install
the optional packages. `set -euo pipefail` is present in both new shell run
steps, and the final `P2_ARTIFACT_WRITTEN` marker is the output gate: absent
JSON/marker means GAP error or timeout, never ALLPASS.

## GAP root-path correction (parent audit)

The earlier env-only `GAP_ROOT_PATHS` mechanism was removed: GAP 4.16 is now
invoked with the documented append form only in the opt-in branch:

```text
gap -l ';/usr/share/gap;/usr/lib/gap' -q -o 12g ci/out/driver.g
```

The ordinary branch keeps the existing `gap -q -o 12g ...` invocation. The
package-install step now fails closed unless it finds both `smallgrp*` and
`anupq*` directories below `/usr/share/gap` or `/usr/lib/gap`, and prints a
`P2_PACKAGE_PATH_PASS` line. The opt-in driver also gates
`GAPInfo.Version = 4.16.0` and prints `GAPInfo.RootPaths` before reading the
requested script. Static YAML/runtime assertions pass, including the
explicit `-l` argument, package-directory gate, version gate, and pipefail.

The workflow changed after the prior workflow hash; its current SHA-256 is:

```text
828e5934aecb131f4f90b993df5e44f1064aec16e03b56e68ef16ed47e1a807b
```

No commit, push, or dispatch was performed.

## Artifact-marker gate correction (2026-08-16)

Static audit found that the runner printed the literal success token
`P2_ARTIFACT_WRITTEN` before construction began, so a GAP error could leave a
misleading log marker. The early line is now
`P2_ARTIFACT_GATE final_marker_only`; the success token occurs only once,
immediately after `WriteFile("ci/out/d972_b4_pquotient_v1.json",...)` at the
end of the complete path. Thus an absent JSON file or absent final marker is
classified as GAP error/incomplete, never as ALLPASS.

Current hashes after this gate-only edit:

```text
search/d972_b4_pquotient_v1.g
56a42b23fe4d832b3220b5adc11a088a2e90ff1357911ab946b59fe2e0bf67e2
.github/workflows/gap-run.yml
828e5934aecb131f4f90b993df5e44f1064aec16e03b56e68ef16ed47e1a807b
```

The workflow YAML parses with all five dispatch inputs. `set -euo pipefail`
covers both optional-package and GAP run steps; the ordinary branch still
invokes `gap -q -o 12g`, while only `with_pquot_packages=true` adds the
package install and `-l ';/usr/share/gap;/usr/lib/gap'`.

## Low-index `*` versus `AbstractProd` audit

`search/gaplib_common.g` documents GAP's canonical-word convention:
`AbstractProd([a,b,c])` evaluates as `c*b*a`, whereas ordinary `a*b*c` is
left-to-right. The current low-index diff replaces several ordinary products
(`compactX*compactY`, `ff*tf`, `compactY^mm*ff`, `t2*ty*ym`, and the conjugate
word) by `AbstractProd`; unless each source equation is intentionally written
in reversed canonical order, those substitutions reverse the group word and
can explain a 972-to-486 regression. The exact semantic finding is static and
does not assert which frozen source convention was intended; restore ordinary
products or add an explicit equality probe against the frozen worker before
interpreting the row-count change.

The competing GAP PID 11232 was still alive at last check (CPU about 823 s),
so no second GAP process or semantic probe was started. Full PQuotient and
SmallGroup results remain UNKNOWN pending an isolated run.

## A_ar membership lane (2026-08-16)

The requested arithmetic-subgroup map cannot be reconstructed from the frozen
material without importing an unproved morphism. I added an independent
fail-closed audit:

```text
search/a_ar_membership_audit_v1.py
search/certs/a_ar_membership_audit_v1_20260816.json
```

The audit re-hashes its four finite inputs and the word-key producer source,
rechecks the preflight/mainrun 324 target rows, uniqueness and equality of
target signatures, both target-table digests, full 1,099,008-row exhaustion,
the K9 finite braid construction, and the S4 54-shadow/kernel scan. It
returns:

```text
status = BLOCKED_UNKNOWN
preflight_target_count_324 = true
mainrun_target_count_324 = true
preflight_mainrun_target_signatures_equal = true
target_table_digest_equal = true
full_target_digest_equal = true
k9_finite_construction_pass = true
s4_finite_kernel_scan_pass = true
typed_arithmetic_map_present = false
complete_A_ar_list_present = false
outside_A_ar_witness_present = false
word_key_artifact_present = false
```

The exact missing object is a typed
`a_M = PR_M o Ih : G_Q -> GT(M)` together with its marking, image subgroup
`A_ar`, compatible field/kernel data, and a row-level membership assignment
(or a complete subgroup list). The K9 certificate supplies only a finite
`G9` automorphism/braid construction; the S4 certificate supplies a finite
kernel/isolation scan. Neither supplies `rho_9`, `rho_S4`, a common-field
map, or `rho_M`. The Escape-28 raw certificate explicitly says “no type
adjudication” and does not contain arithmetic image membership. Consequently
no exact word-key row can be certified outside `A_ar`, and no complete
324-key `A_ar` list is claimed.

Audit hashes:

```text
search/a_ar_membership_audit_v1.py
ce8a3ff37e457f0459269851189ef7404f1bfa304183fd3e58591cd43e5f0e8f
search/certs/a_ar_membership_audit_v1_20260816.json
70ce07610e28c3ccceba703fc88a0a4dea55b6c3e2d0f06db73406054cfed212
```

This audit is a blocker receipt, not an arithmetic non-membership result.

## P2 urgent representation repair

`search/d972_b4_pquotient_v1.g` now explicitly constructs and gates the
marked isomorphism `fullF2=Group(s1^2,s2^2) -> compact_pure` before pulling
each `sh.f` back and taking its F2 preimage. The previous direct
`PreImagesRepresentative(P2Epi, sh.f)` mixed group domains and could produce
a false-success word-key run. The finite checker serializer was also fixed
to emit the frozen flat key form `(m;a,e,a,e,a,e;...)`, not bracketed D9
pairs; its selftest now uses that form. Updated hashes are:

```text
search/d972_b4_pquotient_v1.g
72b7adce6375ee8cc88a196f055e7881b0a1c49f84d2f504cbcccb9af33799d1
search/check_d972_b4_finite_image_v2.py
038c3137bfa3279ce67aa68ab6c061b7d35cb21556ad19dcd515237124219add
```

The requested lightweight P2 selftest was not rerun because GAP PID 11232
was active; no competing GAP process was started. Full P2 remains UNKNOWN.

The runner additionally fail-closes before bounded scans unless
`IdGroup(SmallGroup(8,4))=[8,4]` (Q8) and
`IdGroup(SmallGroup(8,3))=[8,3]` (D8), fixing the requested target-ID
provenance gate.

After this ID-gate addition the authoritative runner hash is
`72a7d5b4fd749b3ed06926145d6a4872e1bdbf4f09deff8ce75b4925d9cdd94e`.

## Frozen-worker handoff correction

Parent audit established that the committed/remote worker at HEAD is the
frozen `323d18de4fadcf4561222995f5b6590bb560cd617048d2e9b54049ae3eea9efd`
blob. The local `f9ad...` hash came solely from an uncommitted nested
`D972Can9`/flat-key change and is not part of this lane. The worker file was
not modified; `P2WorkerExpectedSha` is restored to the committed frozen hash.

Static contract check: P2 consumes only the committed worker's
`R.target_keys` and `R.shadows` fields; target keys are copied as the frozen
strings, while each shadow word is first mapped through the explicit marked
`fullF2 -> compact_pure` isomorphism and round-tripped through `P2Epi`.
The runner therefore does not depend on the uncommitted nested-key shape.
Current authoritative runner SHA is again
`72a7d5b4fd749b3ed06926145d6a4872e1bdbf4f09deff8ce75b4925d9cdd94e`.

## Receipt-binding repair addendum (2026-08-16)

The preceding handoff statement about consuming `R.target_keys` is not
sufficient for a receipt: `R.target_keys` is a sorted `Set(keys)`, whereas
`R.shadows` is the enumeration carrying the words. The runner now sets
`P2TargetKeys` to `List(R.shadows, sh -> sh.key)`, checks 972 distinct keys,
and independently recomputes the frozen sorted-set digest. Thus each emitted
`target_keys[i]` is aligned with `roof_words[i]`.

Before any finite scan, it also rebuilds the canonical rows
`[m,nested_key,signed_word]`, sorts by nested key with a local recursive
comparator, and requires the independently archived word/key digest
`283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930`.
`P2MakeReceipt` and the top-level artifact carry this pinned value; an empty
value is no longer possible. The finite checker and archived word/key checker
pass their selftests after the duplicate-gate cleanup. No P2 dispatch was
performed by this Luna lane.
