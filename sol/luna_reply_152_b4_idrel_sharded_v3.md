# B4 direct IdRel sharded v3 handoff

Status: implementation-ready, not a terminal result.  No production U/GAP
run was made locally and this reply makes no A/B claim.

## Versioned files and hashes

* `search/d972_b4_idrel_logged_onepass_shard_v3.g`
  SHA-256 `0cd1e10a85227de32a30d4c72eadc6db2f318377910bc65b5b755da100309418`
* `search/d972_b4_u_idrel_direct_logged_sharded_v3.g`
  SHA-256 `f0ee35a3bbc5b4092ec470bb691f3acc6d7ba53539f34fa5a08a7612323c2294`
* `search/d972_b4_idrel_shard_v3_regression.g`
  SHA-256 `baf48d841c26500a5d92844e74c8dfb1717406230c29ad3347e4939d9a6bb614`

The wrapper pins helper SHA
`0cd1e10a85227de32a30d4c72eadc6db2f318377910bc65b5b755da100309418`.

## v3 changes

The installed IdRel 2.49 source (SHA
`2836dd6aca49ed7fe0e51d07abb5efb1b7f3ff6b70f17fd1070c6dd44d35ed5e`) calls
`LoggedReduceWordKB` inside the bulk `LoggedOnePassKB` type-1 branches at
source lines 828/833 and type-2 branches at 909/914.  The observed GHA
`no method found for +`, first argument `fail`, is the unguarded continuation
after this nested reduction path (the type-2 bulk append is source 964 and the
final `Append(rules,newrules)` is 973).  v3 never invokes that bulk method.

The helper instead:

1. freezes `frozen_rules` and its fixed `n^2` pair numbering for an epoch;
   accepted candidates accumulate in `accum_rules` without resetting the
   cursor when their count changes (`D972B4SResetEpoch` and
   `D972B4SLoggedOnePassShard`, lines 286--592);
2. processes deterministic pair shards in source order, and uses a bounded
   local copy of the documented logged one-pass/reduction formulas
   (`D972B4SLocalOnePassReduceWord` / `D972B4SLocalLoggedReduceWord`, lines
   118--209), returning `fail` to the current pair rather than entering the
   upstream nested reducer;
3. records pair-local reduction/conjugator failures as rejection-audit tokens
   and continues later pairs.  Global wall, rule, word, log, serialization,
   and local-pass caps remain fail-closed `Error`/UNKNOWN paths;
4. replays each candidate immediately in the original F6 relator equation
   (`D972B4SRuleF6Valid`, lines 261--281).  The source orientation is retained,
   including equal-length lexicographic rules; only equal words are rejected
   (`D972B4SMaybeAdd`, lines 353--378).  This is not the unsound “strictly
   shorter only” filter;
5. installs the bounded local logged reducer for the v1 norm stage, while
   `LoggedRewriteReduce` is an explicit no-op.  Thus no terminal receipt can
   depend on a skipped critical pair: v1 still requires all 486 unique rows
   and the complete 972-row duplicate map to pass the independent F6 replay.

The cursor sidecar is an audit artifact only.  It explicitly writes
`"resumable":false`; rules/base are not serialized, so a new GAP process
starts a new epoch rather than falsely claiming restart resume.

## Light test

Command:

```text
.\gap.ps1 search\d972_b4_idrel_shard_v3_regression.g
```

Result:

```text
D972_B4_SHARD_V3_REGRESSION_PASS upstream=REJECT corrected=ACCEPT rules=3 accepted=1 rejected=0 cursor_next=5
```

The regression exercises the corrected type-1 F6 fixture, method dispatch for
`LoggedOnePassKB`/`LoggedRewriteReduce`/`LoggedReduceWordKB`, immediate output
F6 checks, and a one-pair-per-call epoch test proving that an accepted rule
does not reset the frozen two-rule `2^2` cursor.  It does not construct U.

## GHA handoff example

Use the generic GAP runner with a preamble before reading the wrapper, for
example:

```gap
D972_B4_IDREL_SHARD_PAIRS := 1024;;
D972_B4_IDREL_MAX_PASSES := 32;;
D972_B4_IDREL_MAX_REDUCE_PASSES := 256;;
D972_B4_IDREL_OUTPUT := "<runner-output>/d972_b4_u_idrel_direct_logged_v3.json";;
Read("search/d972_b4_u_idrel_direct_logged_sharded_v3.g");;
```

`D972_B4_IDREL_SHARD_PAIRS := 33124` covers the initial 182-rule epoch in one
call, subject to the external wall cap; smaller shards plus bounded repeated
passes exercise the frozen epoch contract.  A process restart is not a
resume.  Parent must require GAP return 0, independent checker return 0, and
the receipt's explicit terminal status together; partial/capped output is
UNKNOWN.  Prior upstream bulk failures remain runs 31946142376 and
31946603506; v3 has no production run yet.
