# Root release receipt: R07 A0 fresh precision-two endpoint v16

Date: 2026-09-04 JST

## Release ruling

Sol(max) Task802 returned

```text
VERDICT=PASS_A0_CANARY_WIRING_V16
SAFE_TO_DISPATCH_GHA=yes
```

The accepted narrow repair passes the reconstructed five-key `base_receipt`
to the final production argument of `validate_direct_canary`.  The distinct
twelve-key object is still checked as the complete canary.  Producer and
checker production paths each retain 23 generic reached-seed evaluations,
the four typed atom evaluations and every one of the 21,287 precision-two
aggregation buckets.  No old 21,287-generic-call or dense-closure path was
restored.

## Git broker receipt

Root staged only the v16 release implementation and its direct proof/audit
provenance.  The commit and pushed branch head are

```text
commit/head  f72d9173ce2b90b6ce8ad137d4d82ff7b059fe53
branch       sol/r07-explicit-lift-20260825
message      Run A0 fresh precision-two endpoint v16 [fire-fresh-precision2-endpoint-v16]
```

No force push or history rewrite was used.  Unrelated dirty-tree changes were
not staged.

## GHA launch receipt

The push-triggered production release is

```text
workflow     d972-r07-a0-fresh-precision2-endpoint-v16
run/attempt  33836732706/1
job          100910685815 (fresh-endpoint)
head         f72d9173ce2b90b6ce8ad137d4d82ff7b059fe53
event        push
url          https://github.com/tochiazuma0510-alt/shadow-atelier/actions/runs/33836732706
```

At the first post-launch poll, checkout, source authentication, bounded
fixtures, accepted Task625 authentication, and all three parent downloads
passed.  The job entered `Produce and independently check fresh rho2` at
`2026-09-04T04:25:43Z`.  Its final terminal and artifacts remain open.

No fresh rho2, A0, COMMON, compatible lift, fake or Ihara result is declared
before that terminal.  `verified=false`.
