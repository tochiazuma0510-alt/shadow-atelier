# Luna reply 577 — external-owner packed GF(3) worker v4

The four designated files were written only. The external-owner split is
represented: C owns transient normalized primary/companion bases and the live
lead map, while Python owns the durable basis/companion/leads/transcript/
offsets layer and checkpoint manifest. The wire response echoes opaque IDs
and uses compact uint16 reduction codes under `rank_cap < 4096`.

## Files

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_external_owner_gf3_worker_v4.c` | 4516 | `8b9bd1d8d2b7a79b1ae6f7b43b8f2b24ab45dcd2c30203f7661b5a0773d5a9f8` |
| `search/d972_external_owner_gf3_worker_v4.py` | 6198 | `6c2f74f3ee018171dfe72c125f215afe5e5497a3bd7878887e34c7a577956790` |
| `search/check_d972_external_owner_gf3_worker_v4.py` | 1933 | `47b140315b30ab3816bcce86ebeb3609446401a168b799f5a4a77be251cc8758` |
| `sol/luna_reply_577_r07_external_owner_stream_worker_v4.md` | measured after close | measured after close |

## Bounded checks

```text
$env:PYTHONPYCACHEPREFIX=Join-Path $env:TEMP 'd972-ext-v4-cache'
python -B -m py_compile search/d972_external_owner_gf3_worker_v4.py search/check_d972_external_owner_gf3_worker_v4.py
python -B -u search/check_d972_external_owner_gf3_worker_v4.py
```

`py_compile` exited 0. The checker ran serially and returned:

```json
{"compiled_service": "COMPILED_SERVICE_NOT_RUN_NO_COMPILER", "dense_replay": "PASS", "fixture": "PURE_REFERENCE_ONLY", "frozen_cases": 6, "persistence": "NOT_RUN_UNVERIFIED", "random_rows": 40, "reference_seconds": 0.022323}
```

The pure fixture is explicitly reference-only and does not claim compiled,
persistence, resume, RSS, or production correctness. No C compiler was found
(`clang`, `gcc`, `cc`, `cl`). Therefore the actual C-plus-wrapper durable path,
hard-kill/resume, rehashed semantic mutation campaign, compiled RSS, bounded
progress, and v455-envelope calibration were not executed. The implementation
also requires a subsequent audit of full manifest prefix authentication and
compiled response/state cross-binding before production use; the C draft still
needs read-only accepted-basis injection and complete accepted-row response
wiring. No emulator or hard-coded PASS label substitutes for those gates.

TASK565 INTEGRATION: not performed
GRADE-TWO PRODUCTION: not launched
CURRENT GRADE-ONE GHA: unchanged
MATHEMATICAL TERMINAL: none
verified=false

EXTERNAL_OWNER_GF3_WORKER_V4_NOT_READY
