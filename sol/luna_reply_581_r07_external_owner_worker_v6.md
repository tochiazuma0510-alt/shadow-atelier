# Luna reply 581 — external-owner worker v6 static repair

The four designated v6 files were written only. V5 is frozen. V6 changes only
the pinned protocol version/magic to 6 and repairs the listed defects:
declared C lead map, strict CLI, safe count-mismatch termination, fresh
offset digest seeding, exact CLOSED validation, interval-bound transcript
parsing, chronological IDs, pivot-index cursor output, and status-specific
response checks.

## Files

| file | bytes | SHA-256 |
|---|---:|---|
| search/d972_external_owner_gf3_worker_v6.c | 10980 | 487e5a017d7a84176d6d006b92f35c5acd20c9933f53a8342df6484247841f03 |
| search/d972_external_owner_gf3_worker_v6.py | 21734 | d97629cd6214079bed46c8e52092e011d6399187a4d6d36fbc9e5c15e61aa6db |
| search/check_d972_external_owner_gf3_worker_v6.py | 8334 | e5a61546f575d2e7f18382a4ba687311ac1b66600b4e36526c44115eab18d931 |
| sol/luna_reply_581_r07_external_owner_worker_v6.md | measured after close | measured after close |

## Bounded checks

Commands were serial:

    PYTHONPYCACHEPREFIX=<temp> python -B -m py_compile search/d972_external_owner_gf3_worker_v6.py search/check_d972_external_owner_gf3_worker_v6.py
    python -B -u search/check_d972_external_owner_gf3_worker_v6.py

Results: py_compile exited 0. The independent checker exited 0:

    {"compiled_campaign":"NOT_RUN_NO_COMPILER","compiled_service":"NOT_RUN_NO_COMPILER","compiler":"NONE","cursor_reference":"PASS","dense_replay":"PASS","frozen_cases":6,"persistence":"NOT_RUN_NO_COMPILER","pure_fixture":"DENSE_REFERENCE_ONLY","random_rows":40,"record_header_bytes":56,"seconds":0.029320,"wire_header_bytes":88}

No clang, gcc, cc, or cl compiler is available locally. Consequently strict
C compilation, C/Python interoperability, durable-state replay,
hard-kill/resume equivalence, cap fixtures, semantic mutation fixtures,
clean-close, and cursor/finalization execution remain unexecuted. The checker
contains the compiler-enabled campaign but reports every compiled gate as
NOT_RUN_NO_COMPILER here. The dense reference PASS is explicitly
DENSE_REFERENCE_ONLY and is not production evidence.

TASK565 INTEGRATION: not performed
GRADE-TWO PRODUCTION: not launched
CURRENT GRADE-ONE GHA: unchanged
MATHEMATICAL TERMINAL: none
verified=false

EXTERNAL_OWNER_GF3_WORKER_V6_NOT_READY
