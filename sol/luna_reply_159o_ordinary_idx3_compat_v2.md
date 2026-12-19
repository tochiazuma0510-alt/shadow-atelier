# Luna 159o -- ordinary idx-3 prepare-bundle compatibility repair v2

Date: 2026-08-24 (JST)  
Role: producer-side, outcome-free compatibility audit and prepare-only repair  

## 1. Outcome

```text
OLD_V1_TASK_PIN_STALE
OLD_V1_PREPARE_FAILS_CLOSED__OLD_V1_EXECUTE_PIN_CHECK_FAILS_OPEN
V2_CURRENT_TASK_PIN_REBOUND__EXECUTE_REAUTHENTICATION_ADDED
PREREGISTERED_NOT_RUN
UNFROZEN_PENDING_CANARY_DERIVED_MODE_TOKEN
NO_MODE_TOKEN__NO_RUNG_NAME__NO_PREDICATE_EXECUTION
```

The current task is 12,324 bytes / SHA-256
`08be5089fcedd8232b39feb3e7491a83b3dad001ca4c2be122491c5acc7dc85a`.
The v1 producer/preregistration/manifest instead freeze 11,010 bytes / SHA-256
`0fbda66074adc29caa51b240e28aa649fddd3ee51101b7246e77f0ea9c028670`.

An audit of all 18 v1 input pins found exactly one mismatch: this task file.
No mathematical certificate, LINS export, seed, K36/K9/S4 artifact, or prior
checker pin drifted.

## 2. Exact compatibility finding

The two v1 paths behave differently:

- `--prepare` calls `authenticate_inputs()` and therefore stops at
  `PIN_MISMATCH` on the current task before producing a new artifact.
- `--execute` does **not** call `authenticate_inputs()`.  It pins the already
  written preregistration/launch manifest, validates a token against that old
  preregistration, and would then evaluate it without comparing the 18 frozen
  input pins to the live files.

Therefore the literal answer to “will v1 execute fail its stale immutable task
pin?” is **no**: the execute path was fail-open for post-prepare input drift.  It
was not safe to call this compatible merely because the stale preregistration
itself remained immutable.  The versioned repair below both rebinds the one
changed pin and makes future execute fail closed on any later drift.

No token was fabricated to demonstrate this.  The result follows directly from
the control flow, and the no-token gate was tested separately.

## 3. Minimal versioned repair

The v2 source is a full versioned producer, not an overlay or runtime monkeypatch.
Relative to v1 its complete source diff is limited to:

1. v2 source/preregistration/launch-manifest paths and v2 artifact schemas;
2. the current 12,324-byte task pin;
3. an explicit compatibility metadata record containing old/current pins and
   `predicate_or_raw_universe_changed=false`;
4. at the first line of future `execute`, a full `authenticate_inputs()` call,
   followed by exact equality of live pins with `prereg["input_pins"]` before
   mode-token validation or predicate evaluation.

The execute-time guard is:

```text
live_pins, _ = authenticate_inputs()
require(prereg["input_pins"] == list(live_pins.values()),
        "PREREG_INPUT_PIN_DRIFT", ...)
```

It preserves the existing earlier parse-time stop when no token is supplied.

| v2 artifact | bytes | SHA-256 |
|---|---:|---|
| `search/d972_rung_ordinary_idx3_producer_v2.py` | 54,993 | `b8dd453f7647dacc87356b13cb5428674a21bfabe6aa5af3850ac89129eb7211` |
| `search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json` | 46,928 | `1273f6050afaaba01f8dc137042ae191cecd91dea44a1618f665c2e3048e4656` |
| `search/certs/d972_rung_ordinary_idx3_launch_manifest_v2_20260824.json` | 6,175 | `196220e7fd064967ff4b8f4b622ffec5d494d3099e73bc4b26efe8eaf88fd07b` |

The manifest freezes its required future token field
`ordinary_prereg_sha256=1273f605...8e4656`; it does not contain or issue such a
token.

## 4. Same 48-word universe

The complete v1 and v2 `row36_raw_fibre` JSON objects compare exactly equal,
including all 48 coordinate rows, all signed source words, per-row hashes,
reductions, deterministic order, and the word-lift certificate.

```text
raw_cardinality                     = 48
raw_roster_sha256                   = e78d8ad66801a988d9c1ea2498c333626188c738f683da29c91ea96d4ffb3f11
raw_row_digest_roster_sha256        = 19e97449cfde0970b379e3cf7bd982aac6fc4754a3048ccfee1d24ac78e24d0a
source_word_roster_sha256           = fac0d90a32653d15e0d21c006b7ace7e904544c9386e55710d0b135a22dc2d97
maximum signed source-word length   = 78
G36 transversal count               = 23,328
selected Schreier residual generators = 2
```

The following v1/v2 sections are also exactly equal: full LINS shell
authentication, fair shell cover, isolation/diamond, joint marked quotient,
target, both 432 rosters, one-seed predicate contract, all destructive mutants,
and derived reconstruction.  No charming, hexagon, onto, or reduction outcome was
evaluated.

## 5. Prepare-only checks

Commands:

```powershell
python -B search/d972_rung_ordinary_idx3_producer_v2.py --prepare
python -B search/d972_rung_ordinary_idx3_producer_v2.py --prepare
python -B search/d972_rung_ordinary_idx3_producer_v2.py --execute
```

The two prepare runs took approximately 1.9 s and 1.8 s and returned the same
preregistration/manifest bytes and hashes shown above.  The second call used the
immutable-output equality branch; no overwrite with different bytes was allowed.
Both generated JSON files have 18 input pins and zero live mismatches.

The final command supplied no token and stopped before `execute()`:

```text
STATE_STOP MODE_TOKEN_REQUIRED: --mode-token and --mode-token-sha256
```

This was a gate test only.  No candidate row or predicate branch ran and no
receipt/execution manifest was requested or written.

## 6. Current predecessor boundary and first missing datum

During this audit the independent p3-v5 checker became available:

```text
crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p3_v2_20260824.json
bytes  = 22,901
sha256 = 73d4cb3f242d74f796021af922e1771c68f9256bcddedcbe2a277539f79c2781
status = PASS / PENT159N_P3_LITERAL_A18_CROSSCHECK_PASS__SCOPED
```

Like the p2 verdict, it explicitly records
`row36_full_fibre_crosschecked=false` and `claim_cover_crosschecked=false`.
Consequently the current first missing datum is no longer the p3 quotient-level
checker.  It is the already identified prime-local row bridge:

```text
MARKED-QP-COLLECTOR-AND-JOINT-KERNEL-MATERIALIZATION-RECEIPT
```

namely the complete 64-row p2 and 34,992-row p3 receipts plus helper-disjoint
checkers.  Only after those close the four frozen gates may the parent issue an
immutable `ORDINARY_FAIR_SHELL_FIRST` token bound to the v2 preregistration.  The
ordinary producer remains hard-stopped until that external authority exists.

No git, GHA, workflow, or es7ops action was taken.  No checker source was opened
or imported, no outcome receipt exists, and no rung name was assigned.

```text
ORDINARY_IDX3_STATE_STOP__ROW36_CLAIM_COVER_BRIDGES_OPEN__MODE_TOKEN_REQUIRED
```
