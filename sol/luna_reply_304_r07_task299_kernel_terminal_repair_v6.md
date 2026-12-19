# Luna reply 304 - task299 kernel terminal repair v6

Implemented exactly the five authorized v6 paths.  Task299 v1-v5 and all
other paths were left unchanged.  No Python, Node, GAP, GHA, network, or git
command was run; status is **UNEXECUTED**.

## Final identities

```text
producer  11668  b0e454fd80145789340258b6d1e555f7bd55f53ad438ad4c34a27d814396551b
checker   21514  dee5b4f43d435ff67166e62d9ecebd91a8883c6490007273b2e2a5f3ce6959f4
driver     4539  11d287701c49b89a742bc830f6a8475a1eaba030d0aef3015981cc34922af3f9
fixture   10315  4fedd381d527c34249972227b3f62936f9b7daeddf70516745d405ea443a3c46
reply     [self-referential SHA intentionally omitted]
```

The driver pins the producer, checker, and fixture by these exact byte
lengths and SHA-256 values.

## v6 repair and gates

* Producer `compile_case` now requires the exact terminal enum
  `MEMBER`/`NONMEMBER` before Boolean membership comparison.  This closes the
  v5 `MUTATED` terminal acceptance path.
* Each producer mutation compares its canonical object digest with baseline,
  creates and verifies a seal over the object excluding the seal field, then
  runs the semantic compile gate.  The 19/19 summary is assembled only after
  every individual rejection is Boolean-checked.
* Checker mutations independently perform the same canonical-difference and
  reseal checks before independent terminal or receipt replay.  Checker does
  not import producer code and also requires producer mutation records to be
  individually rejected.
* Producer and checker both use explicit Boolean `require` predicates.  The
  producer wrong-nonempty fixture-seal canary is retained; checker now runs its
  own wrong-nonempty fixture-seal canary and records both results in the
  receipt/verdict.
* The driver rejects stale outputs, requires nonempty receipt/verdict/logs,
  runs producer before checker, checks exact success terminals, and compares
  normalized SELFTEST terminals through the documented common value
  `SELFTEST_COMPLETE`.  Production remains typed `STATIC_BLOCKED` and compares
  the normalized producer/checker terminal values.

## Fixture expected values

```text
case                         closure-rank  kernel-dim  3^d-1  Hd1-rank  terminal
nonzero-member                       2          2        8         2     MEMBER
outside-nonmember                    1          1        2         1     NONMEMBER
zero-member                          1          1        2         0     MEMBER
zero-nonmember                       1          0        0         0     NONMEMBER
post-c-cancel                        2          1        2         1     MEMBER
```

The fixture retains plural seeds and distinct named actions, including the
two-seed `m`/`n` case, and the zero-dimensional plus dimension-two/cardinality-
eight canaries.  Producer and independent checker each have 19 mutation
paths, intended result 19 attempted and 19 rejected.  These are static
contracts only because execution is prohibited.

```text
producer wrong-seal canary: required rejection (UNEXECUTED)
checker  wrong-seal canary: required rejection (UNEXECUTED)
producer mutation gate:     19/19 rejected (UNEXECUTED)
checker  mutation gate:     19/19 rejected (UNEXECUTED)
SELFTEST:                   UNEXECUTED
production actual input:   STATIC_BLOCKED
```

This is only an implementation SELFTEST candidate.  Actual A5 and A6 remain
0/3; no lift, fake certificate, or Ihara result is declared.

`TASK304_R07_TASK299_KERNEL_TERMINAL_REPAIR_V6_UNEXECUTED`
