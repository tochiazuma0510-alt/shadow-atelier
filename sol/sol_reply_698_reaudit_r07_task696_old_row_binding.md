# Sol(max) Task698: Task696 old-row binding repair re-audit

## Verdict

`verified=false`

Task696 closes both and only both Task693 blockers.  The scanned bytes are now
authenticated in the consuming pass, and the duplicate/nonnormal lead cases
now traverse the exact production summarizer.  No accepted prepare gate or
actual lead result regressed.

No code, real-data/full replay, block ingest, checker, workflow, GHA, git
operation, or unrelated hardening was performed.  The v220 first-rung
numerator remains `1/6`; A0 actual remains `0/1`.

## Audited inputs

| path | bytes | LF lines | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | `36184` | `429` | `1ea9195f64f20750218772521531c578bef3da61456a0bfa2f6415ba8f3b1f4d` |
| `sol/sol_task_698_reaudit_r07_task696_old_row_binding.md` | `1072` | `23` | `ce80011054ce786b371027d12e0c81e9f9a8606163e2cfa7749fef6512e8a6fa` |
| Task693 failure reply | `8123` | `157` | `fb969dc567da2e854eee68be2a04ae6e182feeb6842abd40f1634696a9416ca8` |
| `sol/luna_task_696_r07_prepare_old_row_scan_binding_repair.md` | `2161` | `41` | `bc5ae06715c624a77cf61cbfd4bda4ad6895bc91e0411b4d3da87febe82bcd33` |
| `sol/luna_reply_696_r07_prepare_old_row_scan_binding_repair.md` | `1800` | `38` | `1b731ae3c3ba982fbcfafdfb413d3fe126ae0b81d318441c82da13821d3e1efd` |
| accepted Task691 envelope audit | `5029` | `109` | `50b5bb9ee4b08b5fb92635467a8ae8d833d2fea61bbdb118f0352dcd235e9a27` |

All six inputs have a final LF.

## F693-1 closure: the consuming scan is authenticated

`packed_first_nonzero` now checks `value <= 80` for every byte in the supplied
packed row before entering the decoding loop or taking an early return.  The
exact charged counterexample

```python
packed_first_nonzero(bytes([1,81]), 8)
```

reaches that production gate and raises `RuntimeError('packed_byte')`.

For each of the four old blocks, `scan_old_rows` obtains the exact typed lower
and companion receipts and opens their files once for the lead pass.  In the
same sequential loop that supplies each 1,514-byte lower row and 18,144-byte
companion row to `analyze_old_row`, it:

1. updates the corresponding SHA-256 state from those exact row bytes;
2. adds their exact byte lengths to the corresponding count;
3. passes the complete slices through the all-byte canonical-range gate;
4. rejects a short slice through the existing exact-width gate and rejects
   any trailing byte at EOF;
5. compares both final counts and both SHA-256 values with the typed receipts;
6. retains the before/after size, `mtime_ns`, and file-identity comparison.

Thus every byte used to derive a lead is authenticated by the receipt in that
same consuming pass.  A stable replacement between the earlier generic blob
authentication and this scan cannot pass the new receipt digest.  There is no
third read pass and no retained row family.

## F693-2 closure: one production lead summarizer

`summarize_old_leads` now owns the production `by_lead` construction,
collision list, bounded nonnormalization list, coefficient-one list, all four
canonical digests, counts, bounded examples, and echelonicity predicate.
`scan_old_rows` returns that helper's result directly.  Both charged fixtures
call the identical helper:

- Two rows at lead 7 produce duplicate count `1`, collision example
  `{'lead':7,'rows':[0,1]}`, canonical collision digest
  `c557517d6dc6bb786415d3467e8f04fba0d8084ef3b64c01ee3b5abf592e6bc6`,
  and `global_echelonicity=false`.
- One row with lead coefficient 2 produces coefficient-one count `0`, the
  exact input row as its sole nonnormalization example, and
  `global_echelonicity=false`.

These are no longer parallel `len/set` fixture calculations, so changes to
the production collision/digest/nonnormal/echelonicity path are visible to
the bounded selftest.

## Actual-result preservation

The repair adds whole-slice validation/hash accounting before accepting a
row and factors the former summary calculation without changing the v480
coordinate map or successful lead values.  Task693's helper-independent scan
already established the actual census, and Task696's one real serial replay
reports the same result after the repair:

```text
rows                              2014
distinct / coefficient-one       2014 / 2014
duplicate count                  0
global echelonicity              true
global leads+coefficients SHA-256 1be9a7a806fbb70f5d9825d865004b049d8c0d092a840a0c31ce951b4d5976ee
coefficient-one row/lead SHA-256  37b054b104688d71d9ee6f3bf356bc06a3e8915156b18ca22c68b86cdb3f91e1
duplicate-list SHA-256            37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570
local-lead SHA-256                b770c161cf5e3628e0628367b1fd16f59008066dd3d2a361b29710514578f68a
```

The reported repaired replay time `6.347734400012996` seconds and peak RSS
`296259584` bytes remain run receipts, not values rerun in this bounded audit.

## Bounded regression checks and boundary

- External-cache serial `py_compile`: PASS.
- Full bounded selftest: exit 0, `status=PASS`.
- Old-row fixture: three lead kinds, one coefficient-two case, four live
  rejections including late byte 81, one duplicate with the exact digest, and
  one nonnormalization example.
- Accepted Task690 matrix is unchanged: input binding `6`, typed blob `11`,
  roster/origin/packet `11`, expression/DAG/record `25`, file safety `7`, and
  HEAD/body envelope `10`.

Static call-path review confirms the accepted input, typed-blob, roster,
expression/DAG, file-safety, envelope, accounting, and memory gates remain on
the production path.  Four new blocks, an independent checker, and any full
presentation or mathematical terminal remain out of scope.

PASS_OLD_ROW_BINDING_REPAIR
