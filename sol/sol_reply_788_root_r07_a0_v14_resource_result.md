# Root R07 A0 v14 actual resource result

Date: 2026-09-04

## Actual run

- run/attempt: `33827097170/1`
- job: `100881980371` (`fresh-endpoint`)
- exact head: `efa92ecae2ac9b7ef6085b20699bf98c9d063029`
- conclusion: `failure`, caused by the producer's external 45-minute timeout
  (exit 124)
- producer/checker step: 2026-09-04 10:48:13--11:33:13 JST
- the independent checker did not start and the success-only residual upload
  was skipped

Every setup, fixture, immutable parent authentication/download, fine deletion,
joint-evaluator construction, four actor atoms and all reached-seed endpoint
gates passed.  The actual measured cardinalities were

```text
L exact nonzero keys      = 21,608
U trie prefixes           = 13,043
G nonzero signature bins  = 21,287
G/L                       = 98.5144%
reached seeds             = 23
```

The generic all-seven direct replay reached `274/21287`.  It entered that
loop at elapsed 27 seconds and its last report was elapsed 2,654 seconds.
The late steady rate was about four calls per 61 seconds, giving roughly 89
hours for the remaining calls if that regime persisted.  This is nearly the
same terminal as v12; full-signature bucketing alone did not reduce this
actual source enough.

## Artifact

- id: `9921293018`
- name: `task640-fresh-rho2-v14-logs-33827097170-1`
- API archive bytes: `925`
- API digest:
  `sha256:64ca872c334f5fb8e837191ac01eb0817aff6c2150e73d8ebe910b485a063f69`
- expiry: `2026-12-03T01:47:38Z`
- downloaded `producer.log`: 9,486 bytes, SHA-256
  `c19fa274c922892ad1a4dd86f69d18c39cb6f1a2adbc72bf1d13b45d24ab905d`

## Exact next repair

`proof_r07_all_path_direct_canary_induction_v509.md` proves that the generic
printed-equation/eleven-occurrence identity is universal in the conjugating
path.  It can be anchored once for each reached seed at the empty path and
propagated to every reached path by the four typed actor recurrences.  On this
actual input that changes the expensive generic call schedule from 21,287 to
23 calls, a factor of approximately 925.5.  The full exact source track,
eleven-slot trie/buckets and complete precision-two aggregation remain.

This run is `UNKNOWN_RESOURCE:time`, not NONMEMBER and not an A0 result.

```text
A0_V14_TERMINAL=UNKNOWN_RESOURCE_TIME
GENERIC_DIRECT_PROGRESS=274/21287
FRESH_RHO2=not_produced
INDEPENDENT_CHECKER=not_started
NEXT_REPAIR=v509_reached_seed_base_plus_actor_induction
A0=false
FAKE_IHARA=not_claimed
verified=false
```
