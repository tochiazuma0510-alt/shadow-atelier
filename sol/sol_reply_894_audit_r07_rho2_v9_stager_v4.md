# Task 894 Sol(max) final narrow audit — rho2-v9 flat stager v4

## 1. Verdict

`VERDICT=PASS` and `SAFE_TO_USE_AS_ADAPTER_ONLY=yes`.

V4 fixes exactly Task884's scope failure.  It restores v2's two
injected-contract return expressions, retains the sole authorized
`records.values()` byte-sum repair, and adds only honest selftest reporting.
I found no other changed production semantics within this narrow audit.

## 2. Exact source and AST result

At v4 lines 353–362, the relevant return expressions are:

```python
"output_roster": list(OUTPUT_ROSTER),
"payload": [receipts[key] for key in (PAYLOAD_RECEIPTS if contract is None
                                       else contract["payload_receipts"])],
...
sum(record["bytes"] for record in records.values())
```

The first two are source- and AST-identical to v2.  Comparing the complete
`stage_flat` functions, the sole v2-to-v4 difference is the requested repair:

```diff
- sum(record["bytes"] for record in
-     (PAYLOAD_RECEIPTS if contract is None else
-      contract["payload_receipts"].values()))
+ sum(record["bytes"] for record in records.values())
```

The complete v3-to-v4 source diff contains only:

1. restoration of those two v2 return expressions; and
2. replacement of the ambiguous single selftest byte field with the default
   total plus separate default/injected labels.

The AST census gave:

```text
v3 -> v4 changed shared functions: stage_flat, selftest
v3 -> v4 all other shared functions: identical
v3 -> v4 non-function top-level AST: identical
v2 -> v4 changed shared functions: stage_flat, selftest
v2 -> v4 sole new function: _default_branch_fixture
v2 -> v4 all other shared functions: identical
v2 -> v4 non-function top-level AST: identical
```

In particular, constants, imports, validators, copy/promotion primitives,
parser, and `main` are unchanged.  `main` still invokes exactly
`stage_flat(args.input, args.output, args.acquisition)`.

I also replayed Task884's distinguishing injected contract, changing only
`rho2.bin` to `alt-rho2.bin` while rebuilding its manifest, receipts, and
roster.  V2 and v4 returned the same production roster; v3 alone returned the
injected roster.  All three returned the same `2096` byte total.  Thus v4 has
removed precisely the observable semantic broadening that caused the prior
FAIL.

## 3. Bounded executions

External-temporary compilation exited 0:

```text
python -B -c "import py_compile,tempfile; py_compile.compile('search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v4.py',cfile=tempfile.mktemp(prefix='task894-',suffix='.pyc'),doraise=True); print('external_pycache_compile=PASS')"
external_pycache_compile=PASS
```

The bounded selftest exited 0 and reported:

```text
python -B search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v4.py --selftest
selftest=PASS
production_default_promotion=PASS
production_default_return=PASS
atomic_promotion=PASS
overwrite_rejected=PASS
positive_stage_path=PASS
negative_no_promotion_success=PASS
staged_output_bytes=2099
production_default_staged_output_bytes=2099
injected_contract_staged_output_bytes=2092
link_mutation=SKIPPED_NO_SYMLINK_PRIVILEGE
```

The labels are now honest: `2099` is the bounded `contract=None` fixture,
while `2092` is the separate injected-contract fixture.  Direct recomputation
gives respectively

```text
default:  1047 + 418 + 84 + 550 = 2099
injected: 1047 + 411 + 84 + 550 = 2092
```

## 4. Exact ordinary three-argument path

An independent temporary probe substituted the same tiny receipt constants
but called exactly:

```python
stage_flat(input_root, output, acquisition)
```

It returned after promotion with no staging sibling left.  The returned and
on-disk rosters were identical:

```text
acquisition.json
authenticated-roots.json
lower-dense.bin
manifest.json
path-signatures.json
rho2-dense.bin
rho2.bin
signature-buckets.json
target-dense.bin
task640-verdict.json
```

The corresponding file sizes were `550, 55, 4, 1047, 3, 12, 3, 3, 4, 418`,
whose sum and returned `staged_output_bytes` were both exactly `2099`.

Calling the same exact three-argument form with a pre-existing destination
raised `RuntimeError: output_exists`.  Its sole `sentinel` file remained
byte-for-byte `keep`, and no extra entry appeared.  Therefore the successful
same-volume rename path and destination-first rejection both pass.

## 5. Static production arithmetic and isolation

Without opening the production artifact, I recomputed the literal source
receipt arithmetic:

```text
payload receipts  = 75,292,109
manifest          =     26,047
verdict           =        418
acquisition       =        550
total             = 75,319,124
```

The literal production roster is the same ten-name roster listed above.

`_default_branch_fixture` is AST-identical to v3, is called only by
`selftest`, restores all six substituted globals in `finally`, and has no CLI
selector.  The CLI exposes only `--selftest`, `--input`, `--output`, and
`--acquisition`; selftest rejects mixing its flag with production arguments.
Fixture-only routing is therefore absent.

## 6. Source receipt and claim boundary

The independently recomputed v4 receipt matches Luna Reply893 exactly:

| file | bytes | LF | CR | BOM | ends LF | SHA-256 |
|---|---:|---:|---:|---|---|---|
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v4.py` | 29738 | 659 | 0 | no | yes | `ce84baea0bc18380af8a20e32eb8862f9adc20ad596c2012e127f8b7b8341a4b` |

This audit used only source inspection and bounded temporary fixtures.  It did
not open the production artifact, implement further changes, or use Git, GHA,
credentials, commits, pushes, or workflows.  No generic hardening is
requested.

This acceptance is only for the flat adapter that binds the fixed rho2 parent.
It declares no grade-two terminal, A0, COMMON, cofinal lift, fake, Ihara, or
Lean result.

VERDICT=PASS
IMPLEMENTATION_ACCEPTED=adapter only
SAFE_TO_USE_AS_ADAPTER_ONLY=yes
GRADE2_TERMINAL=false
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
