# Task 884 Sol(max) narrow audit — rho2-v9 stager v3

## 1. Verdict

`VERDICT=FAIL` and `SAFE_TO_USE_AS_ADAPTER_ONLY=no`.

The sole Task837 production-default failure is genuinely repaired: the
ordinary `contract=None` path now returns after promotion and computes the
receipt contribution with `records.values()`.  However, v3 does **not** limit
its production-function change to that repair.  It also changes the observable
return contract of the injected-contract branch at line 353.  That semantic
broadening is expressly outside Task870/Task884, so this exact release must be
rejected even though its default production behavior is now functional.

## 2. Decisive scope failure

The authorized return-expression repair was only:

```python
sum(record["bytes"] for record in records.values())
```

But the v2-to-v3 `stage_flat` change also contains:

```python
# v2
"output_roster": list(OUTPUT_ROSTER),
"payload": [receipts[key] for key in
            (PAYLOAD_RECEIPTS if contract is None
             else contract["payload_receipts"])],

# v3
"output_roster": list(roster),
"payload": [receipts[key] for key in records],
```

The `payload` rewrite is equivalent for the stipulated dictionaries but is an
unrequested refactor.  The `output_roster` rewrite is observably semantic:
when a supplied contract has a roster different from the production constant,
v2 reports the production `OUTPUT_ROSTER`, whereas v3 reports the supplied
contract roster.

I exercised that distinction with the bounded fixture contract, changing only
the packed filename from `rho2.bin` to `alt-rho2.bin` and keeping its manifest,
receipts, and roster internally consistent.  Both versions promoted the same
ten files and returned the same byte total, but their return values differed:

```text
actual roster contains: alt-rho2.bin
v2 returned roster contains: rho2.bin       (does not match actual)
v3 returned roster contains: alt-rho2.bin   (matches actual)
v2/v3 staged byte totals: 2096 / 2096
```

Whether that latent injected-contract repair is desirable is immaterial here:
it is not the sole authorized return-byte repair and is unnecessary for the
new default-branch fixture.  Thus `SOLE_CHANGE_DISCIPLINE=FAIL`.

The smallest admissible v4 is to restore the two v2 expressions above, retain
only `sum(record["bytes"] for record in records.values())`, and retain the
authorized bounded default-branch selftest plumbing.  No further hardening is
requested.

## 3. Default-path and regression results

I imported v3 with tiny temporary receipt constants and called exactly the
public three-argument form
`stage_flat(input, output, acquisition)`—no `contract` or `trace` argument.
It returned normally after the destination was promoted.  The destination had
the exact ten-file roster, no staging sibling remained, and every returned
receipt size agreed with the staged file:

```text
acquisition.json          550
authenticated-roots.json  55
lower-dense.bin             4
manifest.json            1047
path-signatures.json        3
rho2-dense.bin             12
rho2.bin                    3
signature-buckets.json      3
target-dense.bin             4
task640-verdict.json       418
```

Hence the exact bounded default total is

```text
1047 + 418 + (55 + 4 + 3 + 12 + 3 + 3 + 4) + 550 = 2099.
```

The same exact three-argument probe against a pre-existing destination raised
`RuntimeError: output_exists`; its `sentinel` file and one-entry roster were
unchanged.  This independently regresses the destination-first rejection.

Without opening the production artifact, I also summed only the literal v3
receipt declarations.  They give the fixed production roster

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

and the static default-return arithmetic

```text
payload receipts  = 75,292,109
manifest          =     26,047
verdict           =        418
acquisition       =        550
total             = 75,319,124
```

The external-temporary compile exited 0:

```text
python -B -c "import py_compile,tempfile; py_compile.compile('search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py',cfile=tempfile.mktemp(prefix='task884-',suffix='.pyc'),doraise=True); print('external_pycache_compile=PASS')"
external_pycache_compile=PASS
```

The bounded selftest also exited 0:

```text
python -B search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py --selftest
selftest=PASS
production_default_promotion=PASS
production_default_return=PASS
atomic_promotion=PASS
overwrite_rejected=PASS
positive_stage_path=PASS
negative_no_promotion_success=PASS
staged_output_bytes=2092
link_mutation=SKIPPED_NO_SYMLINK_PRIVILEGE
```

The final `2092` is the older injected-contract positive fixture's total, not
the new default-branch fixture's total.  `_default_branch_fixture` internally
checks and returns the correct `2099`, while `selftest` line 626 prints
`positive["staged_output_bytes"]`.  Luna Reply870's statement that the default
fixture expects `2092` is therefore a reporting error; the code's default
fixture assertion itself is correct.

## 4. Fixture isolation

The new `_default_branch_fixture` is reached only from `selftest`, saves and
restores each substituted global in `finally`, and has no CLI option.  The
production `main` remains AST-identical to v2 and calls exactly
`stage_flat(args.input, args.output, args.acquisition)`.  The parser still
offers only `--selftest`, `--input`, `--output`, and `--acquisition`.

An AST census found only `stage_flat` and `selftest` changed among shared
functions, with `_default_branch_fixture` the sole new function; every other
shared function, including `main`, was identical.  Thus the new bounded test
does reach the real default branch and is not fixture-only production routing.
This part passes, but it does not cure the independent line-353 scope failure.

## 5. Independently recomputed receipts

| file | bytes | LF | CR | BOM | ends LF | SHA-256 |
|---|---:|---:|---:|---|---|---|
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v2.py` | 26855 | 608 | 0 | no | yes | `7fe0ceb960483033bf2a078e5f322521239a0c470e078d735e0be88a7d24a32a` |
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v3.py` | 29442 | 656 | 0 | no | yes | `1edd2bccc0f74e45b7f415bcf08bbc016f9419032631b6c6639b91c0fb719e00` |

These reproduce Reply870's file receipts exactly.  `FILE_RECEIPTS=PASS`.

## 6. Claim boundary

This audit used only bounded temporary fixtures, source inspection, syntax
compilation, and literal receipt arithmetic.  It did not open the production
artifact and performed no implementation, Git, GHA, credential, commit, push,
or workflow action.

The repaired flat staging path does not make rho2 a full A0 result and creates
no grade-two, physical aggregation, physical-column, lift, COMMON, cofinal,
fake, Ihara, project cross-check, or Lean claim.

```text
TASK837_DEFAULT_RETURN_BLOCKER=FIXED
PRODUCTION_DEFAULT_STAGER_RETURN=PASS
ATOMIC_PROMOTION=PASS
EXACT_DEFAULT_ROSTER_AND_BYTES=PASS
EXISTING_DESTINATION_REJECTION=PASS
BOUNDED_SELFTEST=PASS
EXTERNAL_PYCACHE_COMPILE=PASS
FIXTURE_NON_CLI_SELECTABLE=PASS
FILE_RECEIPTS=PASS
SOLE_CHANGE_DISCIPLINE=FAIL
GRADE2_TERMINAL=false
PHYSICAL_AGGREGATION=false
PHYSICAL_COLUMNS=false
LIFT=false
FULL_A0=false
COMMON=false
COFINAL_LIFT=false
FAKE=false
IHARA=false
cross_checked=false
verified=false
SAFE_TO_USE_AS_ADAPTER_ONLY=no
VERDICT=FAIL
```
