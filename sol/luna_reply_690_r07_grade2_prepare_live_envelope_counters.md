# Task690 reply

F668-6 and F668-7 are complete. Canonical HEAD/body authentication is now one
production helper shared with fixtures. Ten live envelope mutations charge a
noncanonical HEAD, wrong parent/stem/schema/body digest, wrong body bytes/hash,
noncanonical body, and wrong body schema/phase/fixture. Five new record
mutations charge wrong old rank, record rank, attempts, FIFO flag, and actor
order. The named cumulative F668-6 matrix emitted by selftest is:

`input_binding=6, typed_blob=11, roster_origin_packet=11,
expression_dag_record=25, file_safety=7, head_body_envelope=10`.

This retains the byte-81, origin, strictly-forward/cyclic, duplicate-lead, and
all previously accepted mutations. Serial `py_compile` and the full selftest
passed.

The real serial replay passed with attempts `[2064,2056,2056,2056]`, 2,014
outer actor rows, 8,056 actor-expression lists, 176 seed-expression lists,
2,014 DAG nodes, and coefficient-pair totals seed 547, actor 1,538,745, DAG
299,414. It reported 8,232 origins, 188,958,668 authenticated bytes,
15,398,340 serialized body bytes, a 1,048,576-byte streaming chunk ceiling,
4.125639300007606 elapsed seconds, and Windows `GetProcessMemoryInfo` peak RSS
295,723,008 bytes.

The serialized body byte string is deleted after canonical/hash validation
and before blob authentication. The parsed JSON object remains retained; no
claim is made about freeing it or the OS cache.

Actual global row-lead scan, independent checker, four block artifacts, and
later Task647 work remain pending. Candidate only, `verified=false`. No
workflow, proof, git, GHA, download, or parallel Python was used.

READY_FOR_SOL_FINAL_PREPARE_PRODUCER_AUDIT
