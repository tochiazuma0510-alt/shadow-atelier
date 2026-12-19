# Luna reply 152: GHA step-12/base-audit failure

## Scope and evidence

Inspected `gh run view 31912139097 --job 95078746739 --log`.
The runner was Ubuntu 24.04, GAP 4.12.1, Python 3.13.14, and DMTCP 4.2.0.
The failed step was `Run or resume one whole-process slice` (step 12 in the
requested job). The decisive tail is:

```text
WORKER_STOP mode=base-audit exit=1
...
Error, usage: Group(<gen>,...), Group(<gens>), Group(<gens>,<id>) at /usr/share/gap/lib/grp.gi:4774 called from
Process completed with exit code 3.
```

The preceding static tests and the DMTCP smoke test passed. The worker ran for
about 36 minutes after `dmtcp_coordinator starting`, so this is not a runner,
artifact, checker, or mathematical A/B result. The GAP error has no caller in
the preserved stderr tail. The failure is nevertheless localized to the first
K9 base-audit action after `MakeGn(9)`: the frozen v1 call
`Size(Group(a1,a2))`, with `a1/a2` general automorphism mappings. The v11
compatibility rewrite to `Group([a1,a2],IdentityMapping(G9))` still reaches the
same GAP 4.12.1 `Group` argument guard; no other `Group` call is reached before
this gate in `D972BuildBase`.

## Non-workflow repair applied

Changed only the worker, its manifest contract, and this reply; no workflow,
credential, commit, push, or dispatch was performed.

`search/d972_dovetail_worker_v2.g` now rewrites the one frozen-v1 needle to
`D972V2MappingGroupOrder([a1,a2],G9)`. The helper materializes the finite K9
action on `AsSSortedList(G9)` using `PositionSorted` and `PermList`, then takes
`Size(Group(perms[1],perms[2]))` with an exact-two-generator gate. This avoids
the GAP 4.12 list-dispatch ambiguity while retaining ordinary permutation
generators. It fails closed on all of:

- finite source cardinality;
- bijectivity and identity preservation of each mapping;
- any image outside the source;
- failed permutation construction or collapsed distinct generators;
- any materialized generator count other than two.

The frozen v1 file and its SHA gate are unchanged. The manifest records the
materialization and gates, with the recomputed contract digest:

```text
e9f7cecb485d1e3f02cce11d6697a429fb703189adba45e4b66b3bc4717703f2
```

## Tests

```text
python -B search/d972_dovetail_producer_v2.py --self-test       PASS
python -B search/check_d972_dovetail_v2.py --self-test          PASS
manifest JSON parse and canonical contract digest              PASS
git diff --check (worker/manifest/reply)                       PASS
```

Per the lane instruction, no local GAP execution was attempted because the
lowindex lane currently owns the GAP slot. Therefore the helper has not been
claimed as GAP-runtime PASS here.

## Next dispatch condition

Parent may dispatch a fresh run from the commit containing the worker and
manifest changes, with `resume_run_id=""` and the ordinary 240-minute slice.
The next run must first show the base-audit step crossing the K9 action gate;
only a completed producer output plus independent checker can establish any
campaign status. This failed run reached no mathematics and supplies no A/B
authority.

```text
RUN_31912139097_MATH_STATUS=NO_CAMPAIGN_REACHED;
RUN_31912139097_FAILURE=GAP_4_12_GROUP_MAPPING_COMPATIBILITY_REWRITE_STILL_REJECTED;
STEP12_REPAIR_STATUS=READY_FOR_PARENT_AUDIT_AND_FRESH_GHA;
```

## Follow-up compatibility repair (local audit)

The helper was corrected after the next GAP 4.12 audit: `Group(perms)` is no
longer used. The manifest contract was recomputed after adding the explicit
arity gate. The current source digests are:

```text
search/d972_dovetail_worker_v2.g
698884e3bd69132461a945e085051e28e363c39de1a93ff38f4b680932ac78da
search/d972_dovetail_manifest_v2.json
c3fd7c97220cad5c20573bc4236fead9a9000d7ed73dd2a22a103601ce5c3f59
```

The manifest canonical contract digest is
`e9f7cecb485d1e3f02cce11d6697a429fb703189adba45e4b66b3bc4717703f2`.
Python producer/checker self-tests, `py_compile`, JSON parsing, and canonical
contract recomputation all pass. No GAP campaign run or workflow dispatch was
performed by this lane.
