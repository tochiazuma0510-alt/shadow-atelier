# Luna reply 409 — A4 every-completed-row checkpoint v17

Status: `TASK409_R07_A4_EVERY_COMPLETED_ROW_CHECKPOINT_V17_IMPLEMENTED_STATICALLY`

Created only the three requested implementation files and this reply.  No
production run, local heavy arithmetic, SELFTEST production phase, GHA
dispatch, commit, or push was performed.

## Exact versioned outputs

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v17.py` | 5596 | `20f1f8d08797d90017d057cf59a30d9a96bdadede64a9823c6fd0a364985963c` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v23.py` | 2554 | `c9fcbf9b4c8d56a6dd773c878b87014cc24e6bdc23e649109de75ebf5963adce` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v31.g` | 3607 | `653dd980b33fe467c4915823e5b0fd31d9b8cdfa97b3ffaadcdbc0a6d5ae0a89` |

The v17 producer pins the frozen v16 wrapper at 15,991 bytes and SHA
`bbd2c2093da3f18d2ea298c5d6955d987d4acbfc6eeb2dc9665abdad556bb2a7`.
Its generated source differs from v16 only by the v25 checkpoint schema,
the exact legacy migration pin, the row checkpoint condition, and the
terminal-reference identity check.  The old v1 migration is one-way and
accepts only bytes `25581`, SHA
`595213bab8936ef10e94ce90ccf526c105d02d871d4dc5d02b6c76cb51593445`,
`next_row=25`, and the pinned legacy producer code identity.  New writes use
v25 and the physical v17 code identity.

After `consume_row` sets `_a4_completed_row=ordinal`, the v17 condition is
unconditionally `checkpoint_path is not None and checkpoint_writes_enabled`.
Thus a partially processed row cannot be checkpointed, rows 25 and 26 seal
as `next_row=26` and `next_row=27`, and a stop in row 27 resumes at row 27.
The existing geometric queue checkpoint schedule after the 6,441 input rows
is unchanged.

The v23 checker pins producer v17 and producer checkpoint v25 while retaining
the v22 independent arithmetic and terminal implementation.  The v31 driver
pins the frozen v30 driver (`76229` bytes,
`bacea39ac0615e0051d5cb59356f45f7fd8b8cd6867bad7b2bc2ec286949575c`),
versions transport/output/marker paths to v31, carries the exact v30 embedded
seeds transitively, pins v17/v23 physical bytes and hashes, and retains
RESUME mode and the 14,400-second cap.

## Bounded gates

Commands and results:

```text
python -B ...v17.py --help
  usage: ...v17.py [-h] [--selftest] [--fixture FIXTURE] [--output OUTPUT] ...

python -B ...v23.py --help
  usage: ...v23.py [-h] [--selftest] [--fixture FIXTURE] [--producer PRODUCER] ...

Python ASCII decode, AST parse, generated-source restore, and compile:
  V17_RESTORE_OK 233607 5a58fa44602f853bd87fd4d4a98a2593f5ae2877c873e87b2a2f6b7a8f1c84c9
  V23_RESTORE_OK 268101 6bee9fe57b9d10af5e9ef024a8510cc94a7733869b5a88cb04ecd494eef5c786

Generated identity pins:
  TASK409_GENERATED_PIN_LOAD_PASS
  TASK409_CHECKER_PIN_LOAD_PASS

GAP parse-only through gap.ps1:
  TASK409_GAP_PARSE_PASS

Driver ASCII/hash/path pin:
  TASK409_DRIVER_PIN_PASS 3607 653dd980b33fe467c4915823e5b0fd31d9b8cdfa97b3ffaadcdbc0a6d5ae0a89

Tiny control-flow fixture (rows 25,26 complete; stop inside 27), plus
independent next_row/self-seal/legacy-identity mutation rejection:
  TASK409_TINY_CADENCE_AND_MUTATION_REJECTION_PASS

AST row ordering gate:
  A4_ROW_CADENCE_AST_PASS completed_assignment=[2559]
  checkpoint_call=[2564] after the completed-row assignment
```

The fixture and gates are deliberately bounded; the 45 MB/31 MB authority
inputs and all 6,441-row arithmetic were not opened locally.
