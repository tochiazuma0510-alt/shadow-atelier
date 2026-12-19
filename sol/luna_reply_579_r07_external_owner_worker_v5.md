# Luna reply 579 — external-owner worker v5 completion

The four designated v5 files were written only. The protocol now uses the
pinned little-endian 88-byte wire header and 56-byte transcript-record header.
C is transient and reads injected accepted state read-only; Python owns the
basis, optional companion, leads, transcript, offsets, incremental digests,
and scalar atomic manifest.

## Files

| file | bytes | SHA-256 |
|---|---:|---|
| search/d972_external_owner_gf3_worker_v5.c | 10970 | 8b7fb8b744762eec09e312ac5bd801d828ddfc4d468c6bdee1bf4465a09e1da8 |
| search/d972_external_owner_gf3_worker_v5.py | 20581 | 61846d53a48d6e99da35605d273f1291893877d3adabf909f938b7d11bbaece3 |
| search/check_d972_external_owner_gf3_worker_v5.py | 7777 | f7814a191af4327f6c45183c62487a5726d8fe68818c0171772892fa138130ee |
| sol/luna_reply_579_r07_external_owner_worker_v5.md | measured after close | measured after close |

## Bounded checks

Commands run serially:

    PYTHONPYCACHEPREFIX=<temp> python -B -m py_compile search/d972_external_owner_gf3_worker_v5.py search/check_d972_external_owner_gf3_worker_v5.py
    python -B -u search/check_d972_external_owner_gf3_worker_v5.py

py_compile exited 0. The independent checker exited 0 and returned:

    {"compiled_campaign":"NOT_RUN_NO_COMPILER","compiled_service":"NOT_RUN_NO_COMPILER","dense_replay":"PASS","frozen_cases":6,"persistence":"NOT_RUN_NO_COMPILER","pure_fixture":"DENSE_REFERENCE_ONLY","random_rows":40,"record_header_bytes":56,"seconds":0.030767,"wire_header_bytes":88}

No clang, gcc, cc, or cl compiler is available locally. Therefore the actual
compiled C/Python interoperability, companion campaign,
checkpoint/hard-kill/resume, cap mutation campaign, RSS/progress, and clean
close gates were not executed. The checker contains the actual compiled
fixture and independent state/corruption inspection for a compiler-enabled
run, but this candidate has no local production-path evidence. No reference
fixture is used as a compiled or persistence substitute, and no unexecuted
path is labelled PASS.

TASK565 INTEGRATION: not performed
GRADE-TWO PRODUCTION: not launched
CURRENT GRADE-ONE GHA: unchanged
MATHEMATICAL TERMINAL: none
verified=false

EXTERNAL_OWNER_GF3_WORKER_V5_NOT_READY
