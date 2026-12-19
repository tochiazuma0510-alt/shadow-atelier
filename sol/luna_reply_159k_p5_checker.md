# Sol-159k P5 独立 checker 報告（2026-08-23）

## 結論

**checker PASS。ただし照合済みなのは literal P5 の成功ではなく、`NOT_RUN` と exact-normalization blocker である。**

- `u0 = uS4`（代表元等式）: **NOT_RUN / NOT_CLOSED**
- exact blocker: `P5-REP-STOP-MISSING-CANONICAL-SINT-IOTA-TANGENT`
- route (a): `BLOCKED_NOT_RUN`
- route (b): `BLOCKED_NOT_RUN`
- route (c): `NOT_RUN_CANDIDATE_ONLY`（昇格禁止）
- P4 full-pullback: **OPEN / 本監査の外**
- literal P5 成功を前提とする Frobenius 行: **自動実行不許可、観測 0 行**
- `verified`: false（Lean 証明書ではない）

正確な terminal は次である。

```text
P5_CHECKER_PASS__LITERAL_P5_NOT_RUN__BLOCKER_CONFIRMED__X2_SMALL_CHECK_PASS
```

## producer/checker firewall

producer から渡されたのは次の immutable 2 ファイルだけであり、受領時に bytes/SHA256 を先に照合した。

| path | bytes | SHA256 |
|---|---:|---|
| `search/certs/d972_p5_representative_closure_receipt_v1_20260823.json` | 5,579 | `9f15d5176d8e10217ebda048100a4049986f262be2f15ecadccb9610f369e444` |
| `search/certs/d972_p5_representative_closure_execution_manifest_v1_20260823.json` | 4,259 | `9330ff8780582ee892cfdc04334b28f9c74da7e69e49ba4fc4e3c9d8f9e06808` |

handoff 後に開いた producer 側ファイルはこの receipt と manifest のみ。producer source、preregistration、helper、report は開かず、import もしていない。manifest に source/preregistration の path/hash が記載されていても、その実体は開いていない。git/GHA/es7ops は不使用。

## 事前凍結した意味論契約と P1--P5 台帳

checker は handoff 前に mail、既存 P1--P5 資料、`ds4`、`u_meas`、model C、S4 pins、および一次 PDF `papers/2405.11725-nonabelian-quotients-gt-elementary.pdf` のページ画像 20--23 を独立に照合し、契約を `p5_closure_checker_baseline_v1_20260823.json` として凍結した。PDF の当該ページは有限群側の構造式を支えるが、intrinsic な `uS4` 代表元または cusp parameter の尺度を与えない。

台帳の裁定は次のとおり。

1. P1: TB1--TB4 framework の継承。今回再証明せず、literal P5 の第一 blocker ではない。
2. P2: 歴史的 Z18-link 項目。代表元 normalization には無関係。
3. P3: C1' + P5' theorem-candidate package が現状の上限。P5' は Kummer cyclic subgroup/field level であり、代表元等式ではない。
4. P4: `A_S4` full-pullback は OPEN。Hol(Z/9) の subgroup census だけでは graph subgroup を排除できず、本便から閉じてはならない。
5. P5: model C 側の `u0` は exact だが、独立に尺度固定された intrinsic `s_int` と `uS4` がなく、literal equality は未確認。

## 代表元と cyclic subgroup を混同できない理由

局所展開を

```text
lambda = uS4*s_int^9*(1+O(s_int))
       = u0*s_meas^9*(1+O(s_meas)),
s_meas = gamma*s_int*(1+O(s_int))
```

と書けば、

```text
u0 = uS4*gamma^-9
```

である。したがって `s_int -> a*s_int` は raw coefficient `uS4` を ninth power だけ変える一方、Kummer class とそれが生成する cyclic subgroup を変えない。また cyclic subgroup の一致は generator の unit-power/orientation も固定しない。

よって

```text
< [u0^-1]_9 > = < [uS4^-1]_9 >
```

から `u0=uS4` を読むことはできない。`s_int` を事後的に `s_meas` の transport と定義して等式を作る操作も、pre-existing representative の比較ではないので不受理とした。

## route 別の受理条件と今回の裁定

### (a) intrinsic marked S4 data からの exact 再計算

有限 exact calculation として受理できるためには、比較前に独立に次が凍結されていなければならない。

- explicit intrinsic `(C_can,t_can,P0,s_int)` over Q
- labelled index-9 cusp における canonical Q-rational parameter `s_int`
- model C からの exact marked Q-cover isomorphism `iota_C`
- `gamma = lim(s_meas/(s_int o iota_C))` の exact 値
- loop orientation/unit convention
- intrinsic 側から独立再計算した exact `uS4`

その上で orientation exponent が 1、かつ `gamma=1`（または同値な直接 rational equality）を exact に示して初めて literal P5 を受理する。現 inventory にはこの入力がないため `BLOCKED_NOT_RUN`。model C の `u0` だけから逆定義する循環計算は不受理。

### (b) monodromy triple の有限群 isomorphism witness

純粋な permutation conjugator は cover/dessin の incidence と marking は固定できても、cusp cotangent line の scalar `gamma` を観測できない。従って route (b) 単独では literal P5 を受理不能で、最大でも C1'/P5'。exact algebraic cover map と cotangent mapを追加すれば、それは実質 route (a) のデータになる。今回 `BLOCKED_NOT_RUN`。

### (c) 凍結 12 素数の factor-pattern campaign

有限個の decomposition/factor pattern は必要条件または反証器にはなり得るが、raw local coefficient を ninth-power rescaling から区別しない。従って仮に 12/12 一致しても `candidate` を越えず、literal P5 へ昇格できない。今回は比較対象となる独立 S4 行もなく `NOT_RUN_CANDIDATE_ONLY`、観測 0 行。

## exact blocker と外部 datum 一行

`P5-REP-STOP-MISSING-CANONICAL-SINT-IOTA-TANGENT`

> Supply an independently specified exact intrinsic `(C_can,t_can,P0,s_int)`, an exact marked Q-cover isomorphism to model C, and the exact first jet `gamma`, with the loop orientation/unit frozen in the same datum; then compare `uS4` and `u0` exactly.

これは「探索を増やす」blocker ではなく、比較対象そのものを well-defined にする normalization datum の欠品である。

## 独立 `u0` 算術と小さい X2 検算

stdlib の有理数演算だけで

```text
u0^-1 = -1423828125/256 = -3^6*5^9*2^-8
valuation vector mod 9 at (2,3,5) = (1,6,0)
ord([u0^-1]_9) = 9
valuation vector mod 3 = (1,0,0), hence cubic class [2]
```

を再計算し、receipt と一致した。ただしこの計算は `uS4` の代表元を与えない。

さらに、別途 pin された同定 `X2=GT(N_S4)=Hol(C9)` を条件として、producer helper を共有せず affine pairs

```text
(a,u),  a in Z/9, u in (Z/9)^x,
(a,u)(b,v)=(a+u*b,u*v)
```

の 54 元を全列挙した。その結果、

- commutator subgroup = translation `C9`（order 9）
- abelianization = `(Z/9)^x = C6`（element-order profile `1:1, 2:1, 3:2, 6:2`）
- mod-3 reduction の kernel = order 9
- image = `AGL(1,3)`、order 6、nonabelian、従って `S3`

を独立再現した。これは small finite-group point の照合済み結果であり、X2 の arithmetic identification 自体の再証明でも literal P5 の閉包でもない。

## adversarial self-tests

checker は次の 7 mutants をすべて拒否した。

1. literal P5 の不正昇格
2. Kummer class/cyclic subgroup と representative の混同
3. permutation conjugator による route (b) の不正昇格
4. prime rows による route (c) の不正昇格
5. transported parameter による等式の製造
6. P5 未成立での Frobenius 自動発火
7. immutable receipt の digest 改変

## 再現と成果物

実行コマンド:

```powershell
python crosscheck/check_p5_closure_159k_v1.py --output crosscheck/verdicts/p5_closure_crosscheck_v1_20260823.json
```

同一コマンドを `%TEMP%` 出力に再実行し、canonical/replay の SHA256 がともに `a1e7a7de7ecd72d5b90910f9815c6116138f57c84024bbfb82800b4304847cbf` であることを確認した。

| artifact | bytes | SHA256 |
|---|---:|---|
| `crosscheck/verdicts/p5_closure_checker_baseline_v1_20260823.json` | 11,000 | `bdaaf7e95d22a442adc113ffcad8ddd2131e8601934feeacfaf0a00d281eb0fa` |
| `crosscheck/check_p5_closure_159k_v1.py` | 19,373 | `8dcc31681114b1c9888449f1b91c959ec6c0a5485a6f013f21b4f3720fba28df` |
| `crosscheck/verdicts/p5_closure_crosscheck_v1_20260823.json` | 3,901 | `a1e7a7de7ecd72d5b90910f9815c6116138f57c84024bbfb82800b4304847cbf` |

