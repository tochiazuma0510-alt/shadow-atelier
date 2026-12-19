# Luna reply 763 — A4 bordered resume repair v3

Implemented the versioned v28/v38/v50 candidate without changing the frozen
v434 theorem or its authority pins.  The producer now scopes ordinary query
continuity per authenticated row, performs live B membership and normalized
coset preflight, writes an authenticated fresh-base HEAD before candidate
work, and retains only shard identities/terminal metadata.  The checker has a
typed RESOURCE path with no positive-kernel dereference, a separate row-27
origin replay, truthful boundary/combined scales, nonempty-K raw grammar, and
one final compact B+K stream comparison.

## Designated outputs

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v28.py` | 88,560 | `60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v38.py` | 33,177 | `c69da9e771bd6f18f1a66f9d870f69fb5e318d8e4188fbe68b288686baaee107` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v50.g` | 13,060 | `08f5be28898c13fcdb54e35ae77edde133d05b19e605cf84ce161e42cbc797d` |

The frozen inputs were read in full as required.  The v50 driver retains the
release URL, 841,367,330-byte archive pin, v26/v36/v25/v35/proof pins, and
original ordinary member-name extraction.  No production archive member was
opened.

## Exact checks and runtimes

```text
python -B -m py_compile search/d972_r07_word_independent_successor_kernel_v28.py crosscheck/check_d972_r07_word_independent_successor_kernel_v38.py
python -B search/d972_r07_word_independent_successor_kernel_v28.py --fixture
python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v38.py --fixture
```

Measured sequential runtimes were 0.242601 s (compile), 0.517271 s (v28
fixture), and 0.285276 s (v38 fixture).  Both fixtures exited 0 and emitted
`status":"PASS"`.  The v28 reached routes include two completed ordinary
queries (`R:25`, `R:26`), row-scoped rebind, next body-before-HEAD write,
resealed alternate HEAD rejection, live accepted-mask and normalized-coset
rejection, fresh-base RESOURCE HEAD durability, boundary scale 2/combined
scale 1 migration, post-base scale-2 row, and two physical-row lifecycle
commits.  The v38 fixture reached typed RESOURCE validation and nonempty-K raw
grammar/final-stream checks.  Peak live large-owner count reported by v28 is
`1`; decoded shard bodies are not retained.

For the ASCII driver generation, an external temporary mirror was used:

```text
D972_R07_A4_TASK552_MODE := "ACTUAL_PRODUCTION";;
Read("search/d972_r07_word_independent_successor_kernel_gha_driver_v50.g");;
```

via `gap.ps1`.  Generation elapsed 2.850079 s (the first successful run was
3.0 s including mirror setup), generated `ci/out/task552_v50.sh` with 10,514
bytes and SHA-256
`e46469b2f6d14442ff6b09efa89ed37a9fc8afae1a4c3d724b302241b850aa55`, and
external
`C:\Program Files\GAP-4.16.0\runtime\bin\bash.exe -n ...\task552_v50.sh`
exited 0.  The generated script was ASCII-only with final LF.

No production authorization is implied.  A separate independent audit of the
candidate and any eventual production execution remains required.

A4 BORDERED RESUME v50: IMPLEMENTED CANDIDATE; INDEPENDENT AUDIT REQUIRED

A4: 1/3 THROUGH ROW 26; ROW 27 NOT ADVANCED

A0/COMMON/COMPATIBLE LIFT/FAKE/IHARA: NOT DECLARED

verified=false
