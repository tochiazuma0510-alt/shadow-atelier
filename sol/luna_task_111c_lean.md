# Luna 委嘱 111c — Bridge G2b（finite-group quotients）

## 0. この便だけで分かる目的・終点

Mathlib の `PreGaloisCategory` が要求する G2 のうち、G2a（有限余積）は前便で閉じた。本便は、その次の一 field だけを扱う。

> canonical same-universe category `CoverCategory.{u,u} k` が、任意の same-universe 有限群 `G` による作用図式の余極限を持つことを、実際の Mathlib typeclass instance として構成する。

新規ファイルは原則として
`lean-arith/LeanArith/BridgeBAffineG2FiniteGroupQuotients.lean`
とし、G2a のファイル分割・namespace・命名と対称にする。数学上または Lean API 上の必然で分割を変える場合は、返信で理由を明記する。

基線は `master@6d509e2100a4eadf1985abd6787834c7d4b48ab8`。開始時に基線との差を記録し、下記 anchor の SHA-256 が違えば編集せず drift を報告する。

| anchor | SHA-256 |
|---|---|
| `lean-arith/LeanArith/BridgeBAffine.lean` | `4d8d1f1b743c80a12bbf7a16b6e6b976e45dcc10637dd15137990e8879d945aa` |
| `lean-arith/LeanArith/BridgeBAffineG1.lean` | `8650244f41e03dcb0615a8a7ca58dbfafe49d669868d22e6dab0340900d17168` |
| `lean-arith/LeanArith/BridgeBAffineG2FiniteCoproducts.lean` | `9391d3f5efc565bc7a82404f376417aa45ae4aedfee991828fa0ebaef536dc24` |
| `lean-arith/lakefile.toml` | `661314c3b7914df241de26e2e6b511c57e21bfa73283d003759eb41668d7f049` |
| `lean-arith/lean-toolchain` | `8e3538e0ab5f81a3ee04927d8838c8c674e0e112838b4b3ce87ec218143276af` |
| `.github/workflows/lean.yml` | `d61796aadad70af56957669667958ba56a209ef1b81e865cf820a7ead64cce23` |
| `docs/notes/lean_axiom_policy_v1.md` | `3fa19f10011775715a2eb395f6abb0f5ddbceca7f53bf896d02f545618287a3b` |

既存 worktree の無関係な dirty / untracked file は利用・整形・削除しない。Git commit / push / workflow dispatch、`GH_TOKEN` の参照は親 broker の仕事であり、本委嘱では一切行わない。

## 1. exact target と射程

Mathlib v4.32.1 の正本 `Mathlib/CategoryTheory/Galois/Basic.lean` における field は次である。

```lean
hasQuotientsByFiniteGroups (G : Type u₂) [Group G] [Finite G] :
  HasColimitsOfShape (SingleObj G) C
```

従って、本便の public instance は概念的に次の強さを持たねばならない（binder 順や universe の実在 API への調整はよい）。

```lean
noncomputable instance coverCategoryHasQuotientsByFiniteGroups
    (G : Type u) [Group G] [Finite G] :
    HasColimitsOfShape (SingleObj G) (CoverCategory.{u,u} k) := ...
```

これは theorem-shaped proxy ではなく、任意の `F : SingleObj G ⥤ CoverCategory.{u,u} k` に対して Mathlib が `colimit F`、`colimit.ι F`、`colimit.isColimit F` を synthesize できる実 instance でなければならない。少なくとも一つの generic witness theorem/example でこの三点を型検査する。

same-universe の意味は、`CoverCategory.{u,u} k` と `G : Type u` に限定するという意味である。arbitrary-universe 版は主張しない。

## 2. 許される実装経路と正直さ

有限群作用図式の余極限を、affine の反変性の下で有限 étale 代数側の極限（固定部分代数など）として構成してよい。あるいは、固定 Mathlib に実在する一般圏論 instance / equivalence から同じ exact typeclass を導いてよい。ただし、次を満たすこと。

- 余極限対象が `CommAlgCat.FiniteEtale` の object であるための `Module.Finite` と `Algebra.Etale` の根拠を Lean term が実際に保持する。
- cocone と universal property を実際に構成するか、実在する `HasColimit` instance へ正当に還元する。
- `Classical.choice` など既存許容 core axiom の使用はよいが、結論そのものを仮定として受け取らない。
- G2a instance を利用してよいが、「有限余積があるから任意の finite-group quotient が自動」という未証明の飛躍はしない。

次は FAIL とする。

- `HasColimitsOfShape ...` を引数/typeclass/局所 axiom として受け、それを返す循環。
- `Nonempty`、`True`、独自 record、単一の候補 cocone だけを返して exact Mathlib field の代用品とする。
- `sorry`、`admit`、新規 `axiom`、`unsafe`、証明を隠す `implemented_by`。
- `PreGaloisCategory` 全体、G2c、`FiberFunctor` のいずれかを先取りして宣言する。
- arbitrary-universe まで拡大したと主張する。

固定 Mathlib に不足定理があり、exact instance を project axiom 無しで構成できず、弱い proxy しか作れない場合は、その proxy を残さず **STOP-G2b / BLOCKED-MATHLIB** とする。blocker は「不足する exact statement」「探索した local source / `#check`」「なぜ既存定理で閉じないか」を有限列挙する。根拠のない opaque carrier を新設して進まない。

## 3. 変更可能範囲

変更候補は次だけである。

- `lean-arith/LeanArith/BridgeBAffineG2FiniteGroupQuotients.lean`
- package の最小 import/manifest 変更（target 化に本当に必要な場合のみ。通常は不要）
- `sol/luna_reply_111c_lean.md`

ただし shared worktree では他セッションと衝突するため、**今回の子は repository file を編集しない**。完成候補は返信内の全文 code block、またはリポジトリ外 `%TEMP%` の一時ファイルとして親へ渡す。親が byte audit 後に remote Git Data API へ載せる。既存ファイルは read-only とする。

workflow file は変更しない。GAP、探索、列挙、Python/Node による数学検算、Web 検索を行わない。封印値、blind 値、`K^(5)` 測定、PSL 量、epsilon bits には触れない。

## 4. 必須の Lean / hygiene gate

候補をリポジトリ外一時ファイルで反復し、最終本文を target path 名で検査できる形にする。必要な import は local Mathlib source と `#check` で確認し、補題名を記憶で捏造しない。

最低限、次を親が再現できる形で返す。

1. `lake env lean LeanArith/BridgeBAffineG2FiniteGroupQuotients.lean` 相当の exit 0。
2. G1、G2a、G2b の target build（少なくとも三対象の個別 build）。
3. public instance と witness theorem の `#print axioms` 逐語結果。許容上限は `{propext, Classical.choice, Quot.sound}`、project axiom 0。
4. 対象 source に `sorry|admit|axiom|unsafe|implemented_by` が無いこと。
5. trailing whitespace、BOM、UTF-8 round-trip の確認。
6. generic `F : SingleObj G ⥤ CoverCategory...` について `colimit F` / `colimit.ι F` / `colimit.isColimit F` が同じ instance から得られること。

ローカル Lean 成功は candidate である。狭義 `verified` は親が作る byte-exact clean commit に対する authoritative GHA success と axiom receipt が揃った後だけ用いる。

## 5. STOP と残件境界

本便が PASS しても閉じるのは、same-universe `CoverCategory` の finite-group quotient field 一個だけである。次は残る。

- G2c: mono/direct-summand 条件。
- full `PreGaloisCategory` instance（G2c 後）。
- arbitrary-universe G1/G2 debt。
- `FiberFunctor` の六 field。
- T2 foundation と、ロック中の T2 import / LA / LE 下流。

G2b を閉じた所で STOP し、G2c へ進まない。

## 6. 返信の必須形式

`sol/luna_reply_111c_lean.md` 相当の本文として、親へ次を返す。

1. 開始 commit、anchor hash 照合、read-only 遵守。
2. `PASS-G2b` または `STOP-G2b / BLOCKED-MATHLIB`。
3. 構成の数学・圏論上の説明と declaration inventory。
4. PASS の場合は新規 Lean file の完全な本文（省略なし）。
5. 各 command、exit code、`#print axioms` の逐語結果。
6. changed paths 候補と、GHA 未実施（親 broker 担当）の明記。
7. 非接触申告と、上記 §5 の残件一覧。

数学的主張を狭める必要が出た場合は、弱い代用品を作らず STOP し、追加裁定が必要なら一問に絞る。
