# Luna Task690 — close F668-6/F668-7 live envelope and accounting

Continue the Task682/686 producer.  Implement only the remaining F668-6 and
F668-7 items; do not add the actual packed-row lead scan or independent
checker yet.  Modify only
`search/d972_r07_grade2_specific_owner_prejoin_v1.py` and write
`sol/luna_reply_690_r07_grade2_prepare_live_envelope_counters.md`.  No
workflow/proof/git/GHA/download/parallel Python.

1. Factor canonical HEAD/body validation into a helper used by real ingest and
   tiny fixtures.  Charge noncanonical HEAD, wrong parent/stem/schema/body
   digest, wrong body bytes/hash, noncanonical body and wrong body
   schema/phase/fixture.
2. Complete the original live mutation roster through existing production
   validators.  In particular add explicit mutations for wrong old rank,
   record rank, attempts, FIFO and actor order.  Retain the already passing
   file/receipt/byte81/origin/forward/duplicate-lead mutations and report a
   named cumulative matrix showing where every F668-6 case is charged.
3. Emit exact honest result fields after real replay:
   attempts per block `[2064,2056,2056,2056]`; outer actor-transition rows
   `2014`; actor-expression lists `8056`; seed-expression lists `176`; DAG
   nodes `2014`; coefficient-pair totals; origin count; authenticated bytes;
   elapsed seconds; serialized body bytes; streaming chunk ceiling; and
   measured process peak RSS bytes.  Use `resource.getrusage` on Unix and a
   small read-only `GetProcessMemoryInfo` query on Windows, with an honest null
   fallback only if neither exists.  Delete the serialized body byte string
   before the blob pass after canonical/hash validation; do not claim the
   parsed JSON object or OS cache is free.
4. Remove or supersede duplicate coarse record checks only when the exact
   production validators already imply them; do not alter accepted semantics.

Run serial py_compile, full selftest and one real prepare replay.  End
`READY_FOR_SOL_FINAL_PREPARE_PRODUCER_AUDIT` or `NOT_READY`.  Actual global
row-lead scan, independent checker, four block artifacts and later Task647
work remain pending.  Candidate only, `verified=false`.
