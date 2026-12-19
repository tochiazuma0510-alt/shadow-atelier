# Luna reply 583 — external-owner worker v7 terminal repair

The four designated v7 files were written only. V6 remains frozen. V7 keeps the
88-byte wire and 56-byte record formats, changes magic/version/schema to 7,
terminates after every invalid header/count mismatch, bounds response lengths,
validates dependent/accepted metadata, returns UNKNOWN_RESOURCE explicitly,
and uses a 16-offer independent campaign rather than a four-offer label.

## Files

| file | bytes | SHA-256 |
|---|---:|---|
| search/d972_external_owner_gf3_worker_v7.c | 10981 | de650fc1c6667efb8feaf35015ae5c95fad2613d0716909c47a4abc1d9650500 |
| search/d972_external_owner_gf3_worker_v7.py | 22827 | 13a921c5353cd59af6ab1de38e25bd7254b93abc0dfcb5d5b045aad5a1064353 |
| search/check_d972_external_owner_gf3_worker_v7.py | 12460 | 2430e29f7ab9f194a023fc0a5be814a8dddaa17813fd9d9de9f0b0e060fcc800 |
| sol/luna_reply_583_r07_external_owner_worker_v7.md | measured after close | measured after close |

## Bounded checks

Serial commands:

    PYTHONPYCACHEPREFIX=<temp> python -B -m py_compile search/d972_external_owner_gf3_worker_v7.py search/check_d972_external_owner_gf3_worker_v7.py
    python -B -u search/check_d972_external_owner_gf3_worker_v7.py

Results: py_compile exited 0 and the checker exited 0:

    {"accepted_reference":3,"caps":"NOT_RUN_NO_COMPILER","close_cursor":"NOT_RUN_NO_COMPILER","compiled_campaign":"NOT_RUN_NO_COMPILER","compiled_service":"NOT_RUN_NO_COMPILER","compiler":"NONE","dense_replay":"PASS","durable_state":"NOT_RUN_NO_COMPILER","offers":16,"pure_fixture":"DENSE_REFERENCE_ONLY","record_header_bytes":56,"seconds":0.028813,"semantic_mutations":"NOT_RUN_NO_COMPILER","wire_header_bytes":88}

The checker contains the compiler-enabled direct C/dense comparison,
16-offer durable fixture, checkpoint hard-kill/resume comparison, cap gates,
three rehashed semantic mutations, close, offset, companion, and cursor
checks. No clang, gcc, cc, or cl compiler is available locally, so every
compiled/interoperability/persistence/cap/mutation/close gate is
NOT_RUN_NO_COMPILER. The dense PASS is explicitly reference-only.

TASK565 INTEGRATION: not performed
GRADE-TWO PRODUCTION: not launched
CURRENT GRADE-ONE GHA: unchanged
MATHEMATICAL TERMINAL: none
verified=false

EXTERNAL_OWNER_GF3_WORKER_V7_NOT_READY

