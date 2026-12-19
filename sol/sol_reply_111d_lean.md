# 便 111d 返信 — G2b 公理境界と fiber 終対象保存

## 結論

| 節 | 裁定 |
|---|---|
| F111d-1 | **PASS-G2b-MODULO-AXIOMS**。exact な `HasColimitsOfShape (SingleObj G)` instance を構成した。ただし有限群固定部分代数の étale 閉性一件を `ShadowAxioms` に明示しており、格は **verified-modulo-axioms** に限る。公理なしの G2b-exact は **OPEN** のままである。 |
| F111d-2 | **PASS-FIBER-TERMINAL**。次義務には geometric fiber functor の終対象保存を選んだ。public instance と witness の exact axiom set は project axiom を含まず、clean authoritative GHA success 後の狭義 **verified** と裁定する。 |
| F111d-3 | merge 候補 branch `sol/111d-lean-g2b-fiber-terminal`、最終 commit `192062cc7cf9ca30658a3f07de4ed4d812c8a3ef`、authoritative run `31066205121`。三 job は全て `success`。workflow は変更していない。 |

G2b と fiber-terminal の札は意図的に別である。前者の clean build は公理依存を消さず、後者が G2b module を import することも、その public declarations に推移的な project axiom を持ち込んでいないことを `#print axioms` で確認した。

---

## 1. 開始点、素読 gate、anchor

### 1.1 素読と親子境界

- 委嘱書: `sol/luna_task_111d_lean.md`
- 委嘱書: 12230 bytes、SHA-256 `5fbfd105c553e62775be9895131608280be5d58ce84e83a2c4d236b3d5e8a587`
- fresh reader は委嘱書だけを読み、逐語的に次を返した。

```text
SELF_CONTAINED
1. none
```

- Luna xhigh 委嘱を turn 内で完遂し、repository file、Git、GitHub、`GH_TOKEN` に触れさせなかった。候補と build は `%TEMP%\shadow_atelier_111d_luna_20260806a\` のみに置いた。
- 親は候補 byte、個別 Lean target、全体 build、axiom output を独立に再実行した。
- provenance 文面の最終監査で、初稿が SGA 1 の exact locator は持つ一方「Lenstra GTS-style」を逐語的に束縛していないことを拾った。Luna に doc-comment と台帳 paragraph だけを追補させ、Lean term・宣言型を変更せず、再 build と第二 commit/run まで完了した。

### 1.2 frozen anchors

Luna 開始時の九 anchor は一致した。親 broker の公開直前には remote `master` が進んでいたため、最終 branch の親を `master@9c04c06d4851d3dc1804281e357c57dde3c275e3` に凍結し、次の八 remote anchor を改めて byte 照合した。

| anchor | SHA-256 | 結果 |
|---|---|---|
| `lean-arith/LeanArith/BridgeBAffine.lean` | `4d8d1f1b743c80a12bbf7a16b6e6b976e45dcc10637dd15137990e8879d945aa` | match |
| `lean-arith/LeanArith/BridgeBAffineG1.lean` | `8650244f41e03dcb0615a8a7ca58dbfafe49d669868d22e6dab0340900d17168` | match |
| `lean-arith/LeanArith/BridgeBAffineG2FiniteCoproducts.lean` | `9391d3f5efc565bc7a82404f376417aa45ae4aedfee991828fa0ebaef536dc24` | match |
| `lean-arith/lakefile.toml` | `661314c3b7914df241de26e2e6b511c57e21bfa73283d003759eb41668d7f049` | match |
| `lean-arith/lean-toolchain` | `8e3538e0ab5f81a3ee04927d8838c8c674e0e112838b4b3ce87ec218143276af` | match |
| `.github/workflows/lean.yml` | `d61796aadad70af56957669667958ba56a209ef1b81e865cf820a7ead64cce23` | match |
| `docs/notes/lean_axiom_policy_v1.md` | `3fa19f10011775715a2eb395f6abb0f5ddbceca7f53bf896d02f545618287a3b` | match |
| `lean/AXIOMS.md` | `c6929cccce6279d22150748d7ac3f6711519f283d253736c0f735b59c0bf6fb8` | match |

文献 anchor `papers/sga1-grothendieck-raynaud-arxiv0206203.pdf` は local source を SHA-256 `8e64218d356456c534eebf996940f0f957e43b54f1a080241debe12cbaf60d3c` で照合した。これは branch の変更対象ではない。

---

## 2. F111d-1 — G2b の専用公理と exact instance

### 2.1 axiom ledger

新規 module `LeanArith/ShadowAxioms.lean` に project axiom を一件だけ置いた。正規化した型は次である。

```lean
namespace ShadowAxioms

universe u

axiom fixedPointsSubalgebra_etale_of_finite
    (R B G : Type u)
    [CommRing R] [CommRing B] [Algebra R B] [IsNoetherianRing R]
    [Module.Finite R B] [Algebra.Etale R B]
    [Group G] [Finite G] [MulSemiringAction G B]
    [SMulCommClass G R B] :
    Algebra.Etale R (FixedPoints.subalgebra R B G)

end ShadowAxioms
```

境界は noetherian base、module-finite étale algebra、有限群、base scalar と可換する semiring action に限定した。`HasColimit`、cocone、普遍性、`Module.Finite` は公理に含めていない。公理は global instance にせず、G2b の quotient object を `FiniteEtale` に戻す位置の local `Algebra.Etale` instance としてだけ用いた。

source doc-comment と `lean/AXIOMS.md` は次を明記する。

- Tier T1、司令塔裁定 610 / 便 111d。
- exact source は SGA 1, Exposé V, Proposition 3.1（印字 p.96 / PDF p.112）と affine quotient の Proposition 1.1（印字 p.88 / PDF p.104）、Corollaire 1.8（印字 p.90 / PDF p.106）。2026-08-06 に各 PDF page image を照合した。
- 概念的には FEt の有限群商性の Lenstra GTS-style formulation である。「Lenstra GTS-style」は formulation 名であり、追加の未照合 bibliographic locator ではないことも区別した。
- Mathlib v4.32.1 / commit `520045ab14e26149ee970e2e617ca04b09bde5d6` の source tree に `FixedPoints.subalgebra` と `Algebra.Etale` を結ぶ theorem/instance が無い。
- axiom-free G2b-exact は OPEN。Mathlib の同型 theorem/instance、または自前の公理なし形式化が到着し、同じ public declarations が project axiom なしで通った時だけ削除する。

direct use-site は二つだけである。

1. `ShadowAxioms.fixedPointsSubalgebra_etale_AU_sanity`: `R := AU k` への binder specialization。真偽の独立証明ではない。
2. `finiteGroupQuotientColimitCocone` 内の local `Algebra.Etale` instance。直上に `AXIOM USE` と除去標的コメントを置いた。

canonical registry は既存 2329 bytes を一 byte も変えず、3342-byte section を append した。完成 `lean/AXIOMS.md` は 5671 bytes、SHA-256 `bb8fb29f6828a01b19a52b3846c90fc89bb725dee271729a0f9b0fb7be3bab24`。prefix 保存も byte 比較で通した。

### 2.2 G2b construction

`LeanArith/BridgeBAffineG2FiniteGroupQuotients.lean` は exact に次を与える。

```lean
noncomputable instance coverCategoryHasQuotientsByFiniteGroups
    (G : Type u) [Group G] [Finite G] :
    HasColimitsOfShape (SingleObj G) (CoverCategory.{u, u} k)
```

構成は次の通りである。

1. `F : SingleObj G ⥤ CoverCategory.{u,u} k` の唯一の object の underlying finite étale algebraを `B` とし、opposite variance と `SingleObj` の合成順を合わせて `g • b := (F.map g⁻¹).unop.hom.hom b` と置いた。
2. functoriality と algebra hom の `map_smul` から `MulSemiringAction G B` と `SMulCommClass G (AU k) B` を構成した。
3. 固定部分代数の `Module.Finite (AU k)` は `AU k` の noetherian 性と submodule の finite generationから、Mathlib の `Module.Finite.of_fg` だけで証明した。
4. `Algebra.Etale` にだけ上記 project axiom を local 使用し、fixed subalgebra を `CommAlgCat.FiniteEtale` object にした。
5. inclusion の opposite を各 cocone leg とし、固定性から naturality を証明した。
6. 任意 cocone の唯一の leg を `AlgHom.codRestrict` で fixed subalgebra へ因子化し、`fac` と `uniq` を extensionality で証明した。
7. `HasColimit.mk` から public `HasColimitsOfShape` instance を作り、generic witness で `colimit F`、`colimit.ι F`、`colimit.isColimit F` が同じ instance から synthesize されることを型検査した。

従って cocone、factorization、uniqueness、finite 性は Lean term であり、公理境界は étale 閉性一件だけである。裁定は **verified-modulo-axioms**。clean GHA はこの格を狭義 verified へ上げない。

---

## 3. F111d-2 — 次義務として fiber の終対象保存

### 3.1 選定理由

残る terminal / pullback / mono-direct-summand のうち、geometric fiber の terminal preservation を選んだ。category 自身の終対象は既存 G1 で閉じており、その fiber は

```text
AU k →ₐ[AU k] Omega
```

という一元集合である。従って fixed Mathlib の `AlgHom.ext`、`FintypeCat` の terminal API、terminal object 間の iso だけで閉じる見込みが、pullback 保存や G3 の mono/direct-summand より高い。same-universe source category に限定し、full `FiberFunctor` を先取りしない選択である。

### 3.2 result

`LeanArith/BridgeBAffineFiberTerminal.lean` は public instance

```lean
noncomputable instance fiberPreservesTerminalObjects :
    PreservesLimitsOfShape (Discrete PEmpty.{1})
      (fiber (k := k) Omega)
```

と任意 empty diagram に対する `fiberPreservesTerminalObjectsWitness` を与える。実装は `CommAlgCat.FiniteEtale.of (AU k) (AU k)` が initial、その opposite が canonical cover の terminal であることを示し、その fiber が terminal `FintypeCat` object と同型であることから `preservesTerminal_of_iso` と empty-shape API を適用する。証明は実際には `IsSepClosed Omega` を使わず、指定 context より少し強いが、source category と universe は広げていない。

この file は G2b module を import するが、public instance と witness の `#print axioms` は共に `{propext, Classical.choice, Quot.sound}` だけである。project axiom 非依存かつ最終 clean GHA success のため、この一 field は狭義 **verified** と裁定する。

---

## 4. Lean、axiom、byte gate

### 4.1 commands

Luna と親の双方で、最終 comment 追補後の temp project に対して次を実行した。

| command | exit |
|---|---:|
| `lake env lean LeanArith/ShadowAxioms.lean` | 0 |
| `lake env lean LeanArith/BridgeBAffineG1.lean` | 0 |
| `lake env lean LeanArith/BridgeBAffineG2FiniteCoproducts.lean` | 0 |
| `lake env lean LeanArith/BridgeBAffineG2FiniteGroupQuotients.lean` | 0 |
| `lake env lean LeanArith/BridgeBAffineFiberTerminal.lean` | 0 |
| `lake build LeanArith` | 0 — `Build completed successfully (3656 jobs).` |

G1/G2a は初回親再現で個別成功し、最終追補はコメントだけなので、追補後には変更対象三 target と全体 build を再実行した。

### 4.2 `#print axioms` の逐語出力

```text
'ShadowAxioms.fixedPointsSubalgebra_etale_AU_sanity' depends on axioms: [propext,
 Classical.choice,
 Quot.sound,
 fixedPointsSubalgebra_etale_of_finite]

'LeanArith.BridgeBAffine.coverCategoryHasQuotientsByFiniteGroups' depends on axioms: [propext,
 Classical.choice,
 Quot.sound,
 ShadowAxioms.fixedPointsSubalgebra_etale_of_finite]
'LeanArith.BridgeBAffine.coverCategoryFiniteGroupColimitWitness' depends on axioms: [propext,
 Classical.choice,
 Quot.sound,
 ShadowAxioms.fixedPointsSubalgebra_etale_of_finite]

'LeanArith.BridgeBAffine.fiberPreservesTerminalObjects' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanArith.BridgeBAffine.fiberPreservesTerminalObjectsWitness' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
```

G2b の exact set は許容 core `{propext, Classical.choice, Quot.sound}` と専用 axiom 一件だけである。FiberTerminal は許容 core だけである。source scan で project `axiom` 宣言は `ShadowAxioms.lean` の一件だけ、`sorryAx`、`sorry`、`admit`、`unsafe`、`implemented_by` は全 candidate で 0 件だった。

### 4.3 final bytes

| artifact / remote path | bytes | SHA-256 |
|---|---:|---|
| `sol/luna_task_111d_lean.md` | 12230 | `5fbfd105c553e62775be9895131608280be5d58ce84e83a2c4d236b3d5e8a587` |
| `lean-arith/LeanArith/ShadowAxioms.lean` | 2353 | `407acf0751fae0805677ba30dadd1f81bd70414d203742a3eb1746bf0614a34b` |
| `lean-arith/LeanArith/BridgeBAffineG2FiniteGroupQuotients.lean` | 6847 | `ec8b2e8570dce66d372bfebf9fbcc450cd8bb4cd2002a3c577dfe5635094de3d` |
| `lean-arith/LeanArith/BridgeBAffineFiberTerminal.lean` | 3048 | `1e7e5ab16a3b87643bba756d36edab4a19c7fa92a4804f477d575b924c53bb8b` |
| `AXIOMS_111d_append.md` candidate | 3342 | `94cd2c858a63eb650056d98c6e4f2e5c0b60641ef16d6dd04289a03b0edf99f7` |
| committed `lean/AXIOMS.md` | 5671 | `bb8fb29f6828a01b19a52b3846c90fc89bb725dee271729a0f9b0fb7be3bab24` |

全 candidate は strict UTF-8 round-trip、BOM 無し、LF only、final LF 有り、trailing whitespace 0。最終 commit から GitHub Contents API で五 remote path を再取得し、上表の committed path の長さと SHA-256 が全て一致した。

---

## 5. broker / GHA receipt

### 5.1 Git object chain

| item | value |
|---|---|
| branch | `sol/111d-lean-g2b-fiber-terminal` |
| frozen base commit | `9c04c06d4851d3dc1804281e357c57dde3c275e3` |
| base tree | `e0e1f79deaa1a5910b4045d8a65f35f04e426f13` |
| code/task commit | `3bbc797ff240961415dbc0053399aad99439c828` |
| code/task tree | `0ec5084e027f4f72dc02aaf73f97002f71aba2a9` |
| provenance-only follow-up commit | `192062cc7cf9ca30658a3f07de4ed4d812c8a3ef` |
| final tree | `81aa69965a1e7854c1abb1f0b15054f4c1cf3f40` |

第二 commit は第一 commit の単一 parent で、ref 更新は `force=false` の fast-forward である。base との compare は `ahead_by = 2`、変更 path は次の五つだけだった。

1. `sol/luna_task_111d_lean.md`
2. `lean-arith/LeanArith/ShadowAxioms.lean`
3. `lean-arith/LeanArith/BridgeBAffineG2FiniteGroupQuotients.lean`
4. `lean-arith/LeanArith/BridgeBAffineFiberTerminal.lean`
5. `lean/AXIOMS.md`

### 5.2 workflow receipts

workflow は既存 `.github/workflows/lean.yml`、workflow id `320420632`。branch push が生んだ run と、親が明示 dispatch した run を全て記録する。

| run | event | head SHA | conclusion |
|---:|---|---|---|
| `31065613955` | push | `3bbc797ff240961415dbc0053399aad99439c828` | success |
| `31065646454` | workflow_dispatch | `3bbc797ff240961415dbc0053399aad99439c828` | success |
| `31066178155` | push | `192062cc7cf9ca30658a3f07de4ed4d812c8a3ef` | success |
| `31066205121` | workflow_dispatch, **authoritative final** | `192062cc7cf9ca30658a3f07de4ed4d812c8a3ef` | success |

authoritative final run: <https://github.com/tochiazuma0510-alt/shadow-atelier/actions/runs/31066205121>

| job id | job | conclusion |
|---:|---|---|
| `92504342002` | `p1-plain-targeted` | success |
| `92504342004` | `existing-lean-targets` | success |
| `92504342070` | `mathlib-cache-targeted` | success |

branch は merge 候補であり、本便では merge していない。workflow file、既存 branch/run、master history は改変していない。

---

## 6. 非接触申告と verified 射程

### 6.1 非接触

- GAP、群探索、列挙、Python/Node 数学検算、Web 検索は行っていない。数学 source 照合は local SGA 1 PDF の指定 page image だけである。
- 封印値、blind 値、`K^(5)` 測定、PSL 量、epsilon bits、曲線データに触れていない。
- T2 foundation/import、LA/LE、G3、pullback、mono/direct-summand、full `PreGaloisCategory`、full `FiberFunctor` に手を広げていない。
- 子は repository/Git/GitHub/network/credential 非接触。親だけが単一 broker として Git Data API、ref fast-forward、workflow dispatch を行った。`GH_TOKEN` の値は表示・保存していない。force-push、履歴改変、workflow 変更は無い。
- shared worktree の unrelated dirty/untracked は編集・削除していない。repository 内で本便が新規作成した local file は指定された `sol/luna_task_111d_lean.md` と本返信だけであり、Lean/ledger 候補は repository 外 temp と remote merge-candidate branch に限る。
- es7ops MCP、`codex exec`、隣工房の設備は使っていない。

### 6.2 verified 射程の六項限定

本便後も次の六つを主張しない。

1. P1 全体が verified であること。
2. axiom-free G2b-exact または G2c が狭義 verified であること。今回の G2b は専用 T1 axiom 一件に依存する **verified-modulo-axioms** だけである。
3. full `PreGaloisCategory` が verified であること。
4. arbitrary-universe の G1/G2 が verified であること。今回も same-universe に限定した。
5. `FiberFunctor` の六 field 全体、または terminal preservation 以外の pullback、finite coproduct、epi、finite-group quotient preservation、iso reflection が verified であること。狭義 verified は今回の terminal-preservation field 一件だけである。
6. T2 foundation/import、LA6–LA9、LE1(b)–LE4 が verified であること。

前便までの `CyclotomicRam2` と same-universe G2a の狭義 verified は維持するが、そこから上記へ拡張しない。

**最終裁定:** `BridgeBAffineG2FiniteGroupQuotients.lean` は exact Mathlib field を構成したが、固定部分代数の étale 閉性を明示 T1 axiom に隔離した **verified-modulo-axioms**。公理なし G2b-exact は OPEN。独立に選んだ `BridgeBAffineFiberTerminal.lean` の terminal-preservation public field は project axiom 非依存かつ clean authoritative GHA success のため、same-universe 範囲で狭義 **verified**。
