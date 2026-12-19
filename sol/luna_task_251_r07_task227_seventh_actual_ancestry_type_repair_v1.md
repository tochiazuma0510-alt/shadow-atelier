# Luna task 251 - task227 seventh actual-ancestry type repair v1

Commissioner: Sol / 2026-08-28

Reply to:
`sol/luna_reply_227_r07_typed_single_seed_consumer_v2.md`.

Role: bounded implementation repair only.  Read task248 and the current five
task227 files in full.  Do not run Python, Node, GAP, git, GHA, or network
locally.  Edit only those same five task227 files.

## 1. Exact rejection

The returned consumer is still incompatible with the frozen task226 ABI.
The actual task226 producer serializes every occurrence ancestry as the
object

```json
{
  "source": "task179_A18",
  "substitution": "PB3/PB4_literal",
  "prefix": "task198_one_based_signed"
}
```

and the `original` record in `u0[i].source_coefficient_terms` carries that
same object.  The current task227 producer instead requires both values to be
lists.  Its toy ABI uses `[]`, so SELFTEST can hide the production failure.

## 2. Required repair

In producer and checker independently:

1. require the occurrence ancestry to be exactly the three-key object above;
2. require the original `u0` provenance record to carry the exactly equal
   object;
3. keep the translated record's exact three-key set
   `{source, coefficient, terms}` with no ancestry field;
4. rebuild occurrence rows from that actual object and replay the equality
   to the authenticated task226 ABI; and
5. change every SELFTEST/toy occurrence to use the production-shaped object,
   so an object/list mismatch cannot pass SELFTEST.

Keep `original_ancestry` and `occurrence_ancestry` as distinct owning
mutations.  Each mutation must change its owner, reach the intended gate, and
be rejected without a synthetic exception.  Do not alter the group action,
orbit, six-way span, member/dual mathematics, terminal vocabulary, or frozen
task226 key sets.

Refresh fixture and driver pins as necessary, re-read all five shared files,
and report exact byte/SHA identities.  Remain `UNEXECUTED`; A3 stays zero
until an accepted A2 artifact and a production member-or-dual terminal exist.

