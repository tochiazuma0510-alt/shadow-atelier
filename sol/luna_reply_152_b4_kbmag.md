# Luna B4 KBMAG bounded lane (v1)

Date: 2026-08-16 (JST)

Implemented the new, versioned candidate-only lane:

- `search/d972_b4_kbmag_v1.g`

It loads the canonical `Ufp`/158 signed relators and exact 972 roof words
from the definition prefix of `search/d972_b4_lowindex_v1.g` (truncated before
`LowIndexSubgroupsFpGroup`, so this lane does not start subgroup enumeration).
The three bounded shards are `shortlex`, `recursive`, and `wreathprod`.
Each receipt carries the canonical target/relator/roof digests, the complete
972-bit reduction vector when available, and a fail-closed status.  A
non-confluent all-reduce is explicitly only a candidate; even confluent
all-pass is marked `CANDIDATE_NEEDS_INDEPENDENT_REPLAY`, never B.

Self-test command (GAP 4.16, wrapper):

```powershell
$tmp=Join-Path $env:TEMP 'd972_b4_kbmag_selftest.g'
Set-Content -LiteralPath $tmp -Value 'D972_B4_KBMAG_SELFTEST := true;; Read("search/d972_b4_kbmag_v1.g");; QUIT;' -Encoding ascii
& .\gap.ps1 $tmp
```

Observed result:

```text
B4_KBMAG_PACKAGE_PASS kbmag
B4_KBMAG_SELFTEST_BEGIN
B4_KBMAG_SELFTEST_PASS confluent=true
```

No heavy canonical KB run was launched locally; the current GAP process was
owned by another lane.  Intended bounded dispatch inputs are, for example,
`D972_B4_KBMAG_SHARD=shortlex`, `D972_B4_KBMAG_MAXEQNS=50000`,
`D972_B4_KBMAG_MAXSTATES=50000`, `D972_B4_KBMAG_MAXWDIFFS=50000`, and
`D972_B4_KBMAG_OUTPUT=ci/out/d972_b4_kbmag_v1.json`.

## Shape/digest audit

The GAP producers now keep the two representations separate:

- `B4LICan9`/`D972Can9` return nested `[[a,e],[a,e],[a,e]]` for the frozen
  orderkey tuple digest (`32e78ca5...465a91`);
- `B4LIKey`/`D972NFTargetKey` flatten those six coordinates only for the
  historical receipt string-key digest (`9c77e676...3b1d62`).

The independent finite-image checker serializer was repaired and its
self-test now binds nested artifact input to the flat receipt string
`(0;0,0,0,0,0,0;1,2,3,4,5,6,7,8,9)`.  Local independent checks:

```text
FINITE_CHECKER_SELFTEST_PASS
WORD_KEY_CHECKER_SELFTEST_PASS
D972_B4_SAT_ENCODER_SELFTEST_PASS
D972_B4_SAT_CHECKER_SELFTEST_PASS
```

The low-index producer was also changed to the worker's `AbstractProd`
convention, including `zc:=AbstractProd([compactX,compactY])^-1` and the
theta condition `AbstractProd([ff,tf])=One(compactPure)`.  The recorded 486
rows was a real pre-fix result (the direct `ff*tf` condition used the wrong
product orientation), not a verdict.  A fresh no-race artifact-only GAP run
is required to confirm the expected 972 rows and both frozen digest gates;
PID 11232 remains active, so it has not been launched yet.

The remaining runtime handoff is exactly one command after that PID exits:

```powershell
$p=Get-Process gap -ErrorAction SilentlyContinue
if ($null -eq $p) {
  $tmp=Join-Path $env:TEMP 'luna_b4_lowindex_artifact_probe_final.g'
  Set-Content -LiteralPath $tmp -Value 'D972_B4_RELATOR_ONLY := true;; Read("search/d972_b4_lowindex_v1.g");; QUIT;' -Encoding ascii
  & .\gap.ps1 $tmp
}
```

Acceptance is `B4_LI_ROWS=972`, target digest
`9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62`, and
tuple digest
`32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91`.
