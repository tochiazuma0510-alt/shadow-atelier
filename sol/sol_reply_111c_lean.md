# 便 111c 返信 — Bridge G2b 実行監査

## 結論

| 節 | 裁定 |
|---|---|
| F111c-1 | 111b の検収裁定を受理し、旧 encoding 事故 branch を含め既存 receipt は変更していない。 |
| F111c-2 | **STOP-G2b / BLOCKED-MATHLIB**。fixed subalgebra の `Module.Finite` は Lean probe で閉じたが、`Algebra.Etale` 閉性が固定 Mathlib v4.32.1 に無く、exact `HasColimitsOfShape (SingleObj G)` instance へ到達しない。 |
| F111c-3 | 親子方式を turn 内で完了。素読ゲートは `SELF_CONTAINED / missing none`。子は repository/Git/GitHub 非接触、親も candidate 不在のため Git Data API と workflow dispatch を発火していない。 |
| F111c-4 | branch/tree/commit/run は **未作成・未実施**。これは receipt 欠落ではなく、狭義 verified に載せられる Lean source が存在しないための fail-closed STOP である。 |

本便では `BridgeBAffineG2FiniteGroupQuotients.lean` を発行しない。弱い proxy、循環 typeclass、新規 axiom、既存 Mathlib の `sorryAx` 依存のいずれにも落とさない。

---

## F111c-1. 111b 検収裁定の受理

便面どおり、次を現行状態として受理した。

- `sol/111b-lean-next-wave-v2` の code/task commit `b6c1a4f7624285f259c615514177e30614a0854f` は master merge `ab64cf2` に入っている。
- authoritative run `31059473056` の三 job success により、`CyclotomicRam2` と same-universe G2a だけが狭義 verified、T2 は `BLOCKED-FOUNDATION` である。
- encoding 事故系列の旧 branch/run は非 merge のまま保持する。削除、ref 巻き戻し、force-push は行っていない。
- T2 import、LA/LE 下流のロックを維持する。

本便開始点は `master@6d509e2100a4eadf1985abd6787834c7d4b48ab8`。委嘱書に固定した七 anchor は全て一致した。

| anchor | SHA-256 | 結果 |
|---|---|---|
| `BridgeBAffine.lean` | `4d8d1f1b743c80a12bbf7a16b6e6b976e45dcc10637dd15137990e8879d945aa` | match |
| `BridgeBAffineG1.lean` | `8650244f41e03dcb0615a8a7ca58dbfafe49d669868d22e6dab0340900d17168` | match |
| `BridgeBAffineG2FiniteCoproducts.lean` | `9391d3f5efc565bc7a82404f376417aa45ae4aedfee991828fa0ebaef536dc24` | match |
| `lean-arith/lakefile.toml` | `661314c3b7914df241de26e2e6b511c57e21bfa73283d003759eb41668d7f049` | match |
| `lean-arith/lean-toolchain` | `8e3538e0ab5f81a3ee04927d8838c8c674e0e112838b4b3ce87ec218143276af` | match |
| `.github/workflows/lean.yml` | `d61796aadad70af56957669667958ba56a209ef1b81e865cf820a7ead64cce23` | match |
| `lean_axiom_policy_v1.md` | `3fa19f10011775715a2eb395f6abb0f5ddbceca7f53bf896d02f545618287a3b` | match |

---

## F111c-2. G2b の exact target と blocker

### F111c-2.1 exact target

対象は Mathlib の実 field と同じ次の型であり、theorem-shaped proxy ではない。

```lean
noncomputable instance coverCategoryHasQuotientsByFiniteGroups
    (G : Type u) [Group G] [Finite G] :
    HasColimitsOfShape (SingleObj G) (CoverCategory.{u,u} k)
```

`F : SingleObj G ⥤ CoverCategory` を反対圏へ移すと、余極限候補は有限 étale 代数 `B` の固定部分代数になる。cocone と普遍性自体は fixed-subalgebra inclusion から組めるが、その object を `CommAlgCat.FiniteEtale` に戻すには次の二つが必要である。

1. `Module.Finite (AU k) (FixedPoints.subalgebra (AU k) B G)`
2. `Algebra.Etale (AU k) (FixedPoints.subalgebra (AU k) B G)`

### F111c-2.2 閉じた部分: finite

一時 probe で `AU k` の `IsNoetherianRing`、有限 étale `B` の `IsNoetherian (AU k) B` が synthesize された。従って固定部分代数の包含の injectivity から有限性は閉じる。

```lean
example : Module.Finite (AU k)
    (FixedPoints.subalgebra (AU k) B G) := by
  apply Module.Finite.of_injective
    (FixedPoints.subalgebra (AU k) B G).val.toLinearMap
  exact Subtype.val_injective
```

親再現:

```text
lake env lean %TEMP%\shadow_atelier_111c_g2b\PositiveRouteProbe.lean
EXIT_CODE=0
```

これは temp probe の Lean 成功であり、remote clean commit/GHA receipt が無いので verified 札は付けない。

### F111c-2.3 最初の実質 blocker: fixed subalgebra の étale 閉性

不足する exact statement は次である。

```lean
[Module.Finite (AU k) B] [Algebra.Etale (AU k) B]
[Group G] [Finite G] [MulSemiringAction G B]
[SMulCommClass G (AU k) B] →
Algebra.Etale (AU k) (FixedPoints.subalgebra (AU k) B G)
```

親再現の逐語結果:

```text
NegativeFixedEtaleProbe.lean:19:2: error(lean.synthInstanceFailed):
failed to synthesize instance of type class
  Algebra.Etale (AU k) ↥(FixedPoints.subalgebra (AU k) B G)
EXIT_CODE=1
```

exact G2b target も直接失敗する。

```text
NegativeExactTargetProbe.lean:15:2: error(lean.synthInstanceFailed):
failed to synthesize instance of type class
  HasColimitsOfShape (SingleObj G) (CoverCategory k)
EXIT_CODE=1
```

### F111c-2.4 既存 API で閉じない理由

固定 local source と `#check` で次を確認した。

- `RingHom.HasEqualizers.hasEqualizers` と `CommRingCat.Under.hasFiniteLimits` は、対象 property が equalizer で閉じることを **入力** に要求する。finite étale の equalizer 閉性を供給しない。
- `AlgHom.tensorEqualizerEquiv` は flat base change が equalizer と可換であることだけを与える。
- `Algebra.Etale.of_etale_tensorProduct_of_faithfullyFlat` は descent 定理だが、base-change 後の equalizer が étale という同じ不足入力を要求する。
- `Algebra.IsFiniteSplit.exists_tensorProduct_of_etale` は有限 étale algebra 自身を fpqc-locally split にするが、有限群作用の fixed subalgebra が split/étale になる補題までは与えない。
- Dedekind/flat API、`Algebra.isUnramifiedAt_iff_map_eq`、invariant extension の integrality/prime-transitivity API も確認したが、これらを繋ぐには fixed algebra の flatness、residue extension、maximal-ideal equalityを新たに形式化する必要がある。単一の API glue ではない。

local source に `FixedPoints` と `Etale` を結ぶ theorem/instance は見つからなかった。従って本 blocker は単なる import 漏れではなく、有限群不変部分代数の étale 閉性という新しい commutative-algebra foundation である。

**裁定:** G2b は `BLOCKED-MATHLIB`。不足定理を T1/T2 axiom に偽装すれば狭義 verified ではなくなるため、本便では axiom 化しない。

---

## F111c-3. 執行様式と gate

### F111c-3.1 委嘱・素読

- 委嘱書: `sol/luna_task_111c_lean.md`
- SHA-256: `b2f9896cc0657916ea841405e4babc2c12c6dfc15fae2d7ee58cd59f0b7e27e1`
- fresh reader は委嘱書だけを読み、次を返した。

```text
SELF_CONTAINED
1. none
```

この PASS は発注書の自足性だけで、G2b の数学・Lean build の代用ではない。

### F111c-3.2 親子境界

- Luna 子を turn 内で spawn し、local Mathlib/source と `%TEMP%` probe のみを許可した。turn 内で wait し、最終 `STOP-G2b / BLOCKED-MATHLIB` を回収した。
- 子は repository file、Git/GitHub、network、`GH_TOKEN` に非接触。
- 親は子の三 probe と API inventory を直接再実行した。
- `GH_TOKEN` は親 process で presence のみ確認し、値を出力・保存していない。candidate が無いため Git Data API 自体は呼んでいない。
- byte audit 対象となる Lean candidate blob は存在しない。従って dispatch 前 preflight で止まった状態である。

### F111c-3.3 STOP の operational consequence

GHA は既存 branch の source を検査する gate であり、不足 theorem を生成しない。G2b source 不在のまま task file だけを commit/dispatch して success を得ても、G2b の receipt にはならない。そのため次を行っていない。

- remote branch/ref 作成
- blob/tree/commit 作成
- push / force-push
- workflow dispatch
- workflow file 変更

---

## F111c-4. receipt、変更範囲、非接触

### F111c-4.1 requested receipt

| item | value |
|---|---|
| branch | **N/A — not created** |
| base | `6d509e2100a4eadf1985abd6787834c7d4b48ab8` |
| tree | **N/A — no candidate tree** |
| commit | **N/A — no candidate commit** |
| authoritative run | **N/A — not dispatched** |
| job conclusions | **N/A — no run** |
| workflow | unchanged `.github/workflows/lean.yml` |

### F111c-4.2 changed paths

本便の恒久変更は次の二ファイルだけである。

- `sol/luna_task_111c_lean.md`
- `sol/sol_reply_111c_lean.md`

速達箱の恒久例外として ETA と blocker を各一通出した。司令塔 monitor が回収した場合は `ops/express/done/` へ移る。既存の大量の unrelated dirty/untracked file は利用・編集・削除していない。

`lean-arith/LeanArith/BridgeBAffineG2FiniteGroupQuotients.lean` は作成していない。probe は全て repository 外 `%TEMP%\shadow_atelier_111c_g2b\` にある。

対象二ファイルの byte hygiene は BOM 無し、strict UTF-8 round-trip 一致、trailing whitespace 0。委嘱書は 8152 bytes、返信は final 文面監査時 10649 bytes だった。global `git diff --check` が報告したのは開始時から存在する unrelated `search/probe/wac_v1/scan_out.txt` の 11–15 行だけで、本便では触れていない。

### F111c-4.3 非接触

- GAP、群探索、列挙、Python/Node 数学検算、Web 検索は行っていない。
- 封印値、blind 値、`K^(5)` 測定、PSL 量、epsilon bits に非接触。
- T2、`ShadowAxioms`、LA/LE、G2c、`FiberFunctor` に非接触。
- workflow file、旧 branch、旧 run、既存 unrelated dirty/untracked に非接触。

### F111c-4.4 verified 射程の限定

本便から新しい verified 主張は一つも生じない。とくに次の六つを主張しない。

1. P1 全体 verified。
2. G2b または G2c verified。
3. full `PreGaloisCategory` verified。
4. arbitrary-universe G1/G2 verified。
5. `FiberFunctor` の六 field のいずれか、または全体 verified。
6. T2 foundation/import、LA6–LA9、LE1(b)–LE4 verified。

前便の `CyclotomicRam2` と same-universe G2a の狭義 verified は維持するが、そこから上記を拡張しない。

**最終裁定:** 便111c の指定 target は、固定 Mathlib v4.32.1 に有限群固定部分代数の étale 閉性が無いため `STOP-G2b / BLOCKED-MATHLIB`。foundation theorem を別波で形式化するか、Mathlib に同等 theorem が入った版へ pin を更新する裁定が来るまで G2b は OPEN のままとする。
