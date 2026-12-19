# Sol(max) Task679 — audit Task678 F668-3 roster binding

Audit only the Task678 delta against F668-3 and its task.  Write only
`sol/sol_reply_679_audit_r07_task678_roster_binding.md`; no code/GHA/git or
200 MB replay.

Check ordered old-block/packet character and index bindings, computed origin
ranges/cursor, all 8,232 sequential origin identities and canonical digest,
all packet count/digest bindings, and that 11 mutations traverse the same
production semantic validator.  Confirm the accepted Task673/676 gates remain
intact.  F668-4--F668-7 are out of scope; request no unrelated hardening.

End `PASS_ROSTER_BINDING_SLICE` or `FAIL_ROSTER_BINDING_SLICE`, with
`verified=false` and no v220 numerator change.
