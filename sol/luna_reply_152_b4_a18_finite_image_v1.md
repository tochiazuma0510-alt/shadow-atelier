# 152-B4 raw A.18 finite-image lane v1

実装したファイルは次の2つです。

- `search/d972_b4_a18_finite_image_v1.g`
- `search/check_d972_b4_a18_finite_image_v1.py`

作業ツリー上の SHA-256 は checker `24561e3835447226de649ea210926a2f4cc3e9c9d63bf65027275d003f6a288`、GAP producer `f76571a14580bf27639677d7fa171e8e8f852f636cbf4c841ff2cbfde548af08` です。

既存の rho-tail lane は再利用していません。GAP 側は固定した finite-group shelf に対して `GQuotients` を走らせ、Python 側は producer を import せず receipt を再生します。変更・commit/push/dispatch はこの agent では行っていません。

## 固定した数学入力

Python/GAP の双方が次を byte SHA と再計算 digest の両方で固定します。

| object | SHA-256 |
|---|---|
| source JSON | `c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9` |
| word artifact file | `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9` |
| original 158 rows | `12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e` |
| raw A.18 140 rows | `1f0cacaa20ab8474245f30568469de807b5877b2ca7dd0d6668c9b8956750722` |
| raw A.18 presentation (18+140) | `783d7d80f472fbf6abc8a2f58454048de361e95774c76ce1c511982bb44eb305` |
| unconditional D-tilde 972 | `32cdc85b315817e939feca628bc15235a55664157ca1e272815a53f1de4631ef` |

The five maps are the literal `123`, `234`, `12,3,4`, `1,23,4`, `1,2,34` substitutions of the 28 marked rows. The receipt generator order is explicitly `(x45,x14,x24,x15,x25,x12)`. The checker evaluates every one of the 158 presentation rows and every one of the 972 D-tilde rows.

## Finite shelves

The GQuotients shelf includes `S3,S4,A4,A5,D10,D14,D18,D22,D26`, the existing small matrix/permutation targets `PSL2_7,PGL2_7,PSL2_8,PGL2_8`, and the existing v3 targets `PSL2_11,SL2_11,PGL2_11,PSL2_13,SL2_13,M11,PSL3_3`. Each target is converted to a permutation group, its order is checked, and each returned six-image subgroup is checked to have exactly the target order before a receipt is emitted. Static GAP API audit confirms that `DihedralGroup(IsPermGroup,n)` takes the group order `n` in this installation/convention (the repository smoke test uses `DihedralGroup(IsPermGroup,8)` for D8 and existing probes pass `2*n`); the producer therefore uses arguments `10,14,18,22,26`, not polygon parameters `5,7,9,11,13`.

The PackageGT N19 tuple is included only as a typed shelf audit. It is the PB4 tuple printed in `search/probe/wac_v1/pentagon_check.g` and PackageGT's `subGrPB4_org35` documentation. The producer computes its PB4 central image and rejects it as `REJECTED_PACKAGEGT_PB4_CENTER_NOT_K05` because the center image is nonidentity (explicit image under the pinned tuple: `[5,6,4,3,1,2,7,9,8]`). Thus it cannot be silently treated as a K(0,5) six-generator image. This is a fail-closed type gate, not a finite-image result.

## Receipt contract and terminal meaning

Candidate receipts have schema `d972-b4-a18-finite-image/v1`, complete six permutation images, target/order/degree, epimorphism index/count, all input digests, `raw_relator_bad_count=0`, and the first D-tilde defect. The independent checker additionally recomputes the generated subgroup order, all raw relators, all D-tilde defects, and the declared first-defect word/image. Any old `rho_words`, `rho_tail`, `rho_orbit`, or `rho5` field is rejected; `rho_tail_used` must be explicitly false.

The only promoted checker status is `B4_A_CANDIDATE_RAW_A18_FINITE_IMAGE_CROSSCHECKED`, and it remains a finite-image candidate. Zero epimorphisms and finite-shelf all-pass are `UNKNOWN_RAW_A18_FINITE_IMAGE_NO_EPIMORPHISM` / `UNKNOWN_RAW_A18_FINITE_IMAGE_ALLPASS`; neither is B.

## Checks run

The GAP writer was hardened to use `OutputTextFile` + `SetPrintFormattingStatus(false)` + stream `PrintTo` + `CloseStream`; this avoids GAP's line-wrap insertion in JSON receipts. Without running local GAP, the following passed:

```text
python -m py_compile search/check_d972_b4_a18_finite_image_v1.py
D972_B4_A18_FINITE_IMAGE_V1_SELFTEST_PASS
D972_B4_A18_FINITE_IMAGE_V1_FINAL_MARKER status=PASS
git diff --check -- search/check_d972_b4_a18_finite_image_v1.py search/d972_b4_a18_finite_image_v1.g
```

The GAP file is therefore GHA-ready for the existing `gap-run.yml` wrapper. Recommended target dispatch uses `script=search/d972_b4_a18_finite_image_v1.g`, `out_dir=ci/out`, and a quote-free preamble such as:

```text
D972_B4_A18_FINITE_MODE:="target";;D972_B4_A18_FINITE_TARGET_INDEX:=1;;D972_B4_A18_FINITE_SHELF:="gquotients";;
```

Use `D972_B4_A18_FINITE_TARGET_INDEX` 1--20 one target per GHA run; use `D972_B4_A18_FINITE_SHELF:="packageGT_N19"` only for the explicit typed rejection audit. No GHA run was dispatched here.
