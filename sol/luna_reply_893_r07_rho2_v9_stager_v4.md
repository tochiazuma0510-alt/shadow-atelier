# Luna Reply 893 — rho2-v9 flat stager v4

## Scope

Created `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v4.py` from v3.
The v2 injected-contract expressions were restored exactly:

```python
"output_roster": list(OUTPUT_ROSTER),
"payload": [receipts[key] for key in (PAYLOAD_RECEIPTS if contract is None
                                       else contract["payload_receipts"])],
```

The sole default return-byte repair remains:

```python
sum(record["bytes"] for record in records.values())
```

The bounded default-branch selftest plumbing is retained. Its report now
distinguishes the totals: the real default fixture is `2099`, while the
injected-contract fixture is `2092`.

No other refactor or hardening was made. No commit, push, or GHA action was
performed.

## AST/source diff

AST-changed shared functions versus v3: `stage_flat`, `selftest` only.
`stage_flat` contains the two restored v2 return expressions; its production
staging and default return-byte semantics otherwise remain v3. `selftest` only
changes report labels/fields to expose both fixture totals.

## Verification

External temporary-pyc compile:

```text
python -B -c "import py_compile; py_compile.compile('search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v4.py',cfile=r'C:\\Users\\81905\\AppData\\Local\\Temp\\task893-v4-final.pyc',doraise=True); print('external_pycache_compile=PASS')"
external_pycache_compile=PASS
```

Bounded selftest: `PASS`.

```text
production_default_promotion=PASS
production_default_return=PASS
production_default_staged_output_bytes=2099
injected_contract_staged_output_bytes=2092
staged_output_bytes=2099
```

Exact production receipt arithmetic remains:

```text
payload receipts = 75,292,109
manifest        =     26,047
verdict         =        418
acquisition     =        550
default total   = 75,319,124
```

## File receipts

| file | bytes | LF | CR | BOM | ends LF | SHA-256 |
|---|---:|---:|---:|---|---|---|
| `search/stage_d972_r07_targeted_grade2_rho2_v9_flat_v4.py` | 29738 | 659 | 0 | no | yes | `ce84baea0bc18380af8a20e32eb8862f9adc20ad596c2012e127f8b7b8341a4b` |

`READY_FOR_NARROW_SOL_AUDIT=yes`
