# 便 159i — IDX3 repair producer v2

## 結論

有限群側の repair は大きく進んだが、算術選択は **`BLOCKED_UNKNOWN_ARITHMETIC_SELECTION`** で止めた。terminal は

```text
IDX3_ARITHMETIC_UNKNOWN_JOINT_MARKED_FROBENIUS_ROWS_MISSING
```

である。frozen 972 canonical rows 上の指数 3 部分群を完全列挙すると、正規 1 本だけでなく **非正規 12 本**が存在する。成分射影 (K9=108)、(N_{S4}=54) をともに全射するものは 6 本、さらに Ihara の正確な複素共役 row ((m,f)=(17,1)) を含むものは **2 本**である。最終 2 本は

| candidate | exact 324-key roster SHA256 |
|---|---|
| `IDX3-NN-09` | `994df2d1bd03d97426e2257322e6c9fb2a101bfe5c4a5db8be10177c17f23364` |
| `IDX3-NN-12` | `e2dbe380afd89bffe5812c20a4d1e8392df566db7dedff3acf988323b9c438a9` |

である。unit exponent/orientation の未固定と整合する 2 択であり、joint marked Frobenius datum なしに一方を選んでいない。receipt の `selected_A_cand` は明示的に `null`、arithmetic image rows と両方向 arithmetic witnesses は空である。

324 の主張は引き続き裁定 970 の P1–P5 相対であり、本 producer は `escape28` や scalar `972/3` を classifier に使っていない。

## 1. semantic source に必要だった三つの訂正

### 1.1 指数 3 は normal とは限らない

開示文書 §4.1 の

> 指数 3 部分群 ⇔ 全射 (X\to C_3) の核

は normality を暗黙に仮定しており、そのままでは偽である。frozen group law から lexicographic greedy generators `[1,9,81,162]` を得て、全 (6^4=1296) generator assignments (X\to S_3) を 972×4 Cayley edges 上で悉皆した。結果は

```text
Hom(X,S3) total       36
image-order histogram {1:1, 2:9, 3:2, 6:24}
distinct S3 cores     4
index-3 subgroups     normal 1 + nonnormal 12 = 13
```

である。`Hom(X,C3)` は確かに (d=1) で、唯一の正規 kernel は (m\in\{0,8,9,17\}) の各 81 rows、χ_vir 非全射なので除外される。しかし、これは 12 本の非正規 index-3 subgroups を除外しない。各非正規 subgroup は transitive (S_3) coset action の point-stabilizer preimage である。任意の index-3 subgroup の coset action image は (C_3) または (S_3) なので、この列挙は有限完全である。

### 1.2 複素共役は m=17

原文 pin は (mathrm{Ih}(c)=(\lambda,f)=(-1,1))。(N_{ord}=18) では (m=(\lambda-1)/2=17pmod {18}) である。frozen word artifact の empty-word rows は exact に row 0 (`m=0`) と row 891 (`m=17`) の 2 本で、`m=8,f=1` row は存在しない。

従って開示文書の `m=8` は mod 18 の (u=-1) を誤用した wrong-modulus canary として拒否した。12 本のうち row 891 を含むものは 4 本、component-surjective 6 本との交叉が上記 2 本である。

### 1.3 global C3 と relative C3 の型

(G_{\mathbf Q}\to P\Gamma L(2,8)/PSL(2,8)\cong C_3) を literal な global quotient と読むと、normal kernel を持つ cyclic cubic Galois extension over (mathbf Q) になる。一方、(mathbf Q(\zeta_3,\sqrt[3]{\beta})/mathbf Q) は (eta=2,3) で一般に (S_3) extension であり、(C_3) なのは (mathbf Q(\zeta_3)) 上の relative extension である。その cubic subfields over (mathbf Q) は非 Galois である。

これは単なる表記差ではない。実際、324-row survivors は nonnormal (S_3)-type、唯一の normal (C_3) kernel は χ_vir gate で落ちた。従って開示文書の linkage 同定は **`FAIL_AS_STATED_BASE_FIELD_TYPE_MISMATCH`** とした。修理には (mathbf Q) と (mathbf Q(\zeta_3)) の間の restriction/base-change/conjugation diagram が必要である。

## 2. finite census と canaries

word rows を GAP-native right action で再生し、CV-6 の反準同型座標 (g=\tau(f)=f^{-1}) により (3.53) を

\[
g_{12}=\Phi'_{m_1,g_1}(g_2)g_1,
\qquad x\mapsto x^{u_1},\quad y\mapsto g_1y^{u_1}g_1^{-1}
\]

として実装した。972/972 word round-trip、972/972 Thm 4.3 coordinates、各 (m) の frozen (9\times9) direct product、right Cayley generator maps の permutation 性、972 inverses を fail-closed で確認した。

12 subgroup はすべて exact 324 row indices、canonical-key digest、generators、324 inverse/inclusion checks、generator Cayley-edge digest、core order 162 を receipt に持つ。component gate の内訳は次である。

| candidates | K9 image | NS4 image | 27-per-m/full projection | count |
|---|---:|---:|---|---:|
| `NN-01..03` | 36 | 54 | FAIL | 3 |
| `NN-04..05` | 108 | 36 | FAIL | 2 |
| `NN-06` | 108 | 18 | FAIL | 1 |
| `NN-07..12` | 108 | 54 | PASS | 6 |

開示文書の five canaries は corrected form で機械化した。

1. **C-1**: 各 subgroup に最小 outside row を 1 本加えた 325-set は explicit product で閉包破れを出し、subgroup generators と outside row は X 全体 972 を生成した。
2. **C-2**: 12 nonnormal subgroups はすべて (m) の 12 値を持ち χ_vir 全射。normal kernel は 4 値だけで除外。
3. **C-3**: 全 972 universe が Thm 4.3 の (delta_3=r^{\varkappa(m)}) を満たすので各候補の 324 rows も通過。
4. **C-4 corrected**: identity row 0 と complex-conjugation row 891 (`m=17`, empty word)。wrong `m=8` mutant を別に拒否。
5. **C-5**: 6 survivors だけが各 (m) 27 rows、(k\to\mathbf Z/9) と (pi\to\Pi_m) の両射影全射、各 (pi) に一つの (k\bmod3) を持つ。残り 6 は成分射影で除外。

追加 mutant は normal-only enumeration、`d=1 => no 324`、first 324 rows、scalar 972/3、component gate omission をすべて拒否した。

## 3. beta=2 / beta=3 と Frobenius stop

競合を隠していない。

- 独立 datum の candidate は (eta=2)。
- frozen `P-K9U-1` は (mathbf Q(\zeta_9,\sqrt[9]{3})) を予言していた。
- pinned prior measurement `sol123_p8_a_class_v1_20260813.json` は ([a]=[2]^7)、support `[2]`、order 9。pinned TRIAD receipt は frozen prereg の `(u2)` branch、すなわち P-K9U-1 miss を記録する。

producer は (p\equiv1\pmod9) の最初の 12 primes について、least primitive root (g)、(zeta_9=g^{(p-1)/9})、(eta^{(p-1)/9}=\zeta_9^epmod p) の規約で (eta=2,2^7,3) の予測表を生成した。12/12 primes で beta 2 と 3 は区別可能だった。

しかし、比較対象となる authenticated observed tuple

```text
(prime ideal / zeta9 embedding,
 observed D972 k and unit normalization,
 observed arithmetic PSL/PGL Frobenius coset,
 common restriction value)
```

は pinned inputs に存在しない。P5′ cert は `unit_exponent_set=[1,2,4,5,7,8]` を残し、`numeric_local_class_read=false` である。このため beta=2 の prior field measurement を canonical row marking へ昇格せず、Frobenius match は `NOT_RUN_MISSING_OBSERVED_MARKED_ROWS` とした。最終 2 候補の orientation を捏造しない停止である。

## 4. repair payload (i)–(vi)

| item | producer v2 outcome |
|---|---|
| (i) canonical common H | 4 distinct (S_3) cores/quotients と 12 point-stabilizer preimages を完全列挙。component+complex conjugation 後 2。算術 H の選択は OPEN |
| (ii) total `res1/res2` | finite (X\to S_3) maps は全候補で収録。component 別の marked arithmetic restrictions と unit/conjugator は欠品 |
| (iii) Γ table/presentation/generators | exact 324 rows/generators/Cayley-edge/inverses は全 12 で完成。`Gal(L1L2/Q)` 同定は未発行 |
| (iv) typed Galois generator rows | NOT_RUN。named Galois/Frobenius generators が欠品 |
| (v) 324 rows + subgroup witnesses | finite candidates では完成。arithmetic `image_to_A` / `A_to_image` は未発行 |
| (vi) `PR_M o Ih` 独立算術証明 | BLOCKED_UNKNOWN。joint marked Frobenius rows と type-correct base-field diagram が最初の欠品 |

## 5. artifacts と再現

| path | bytes | SHA256 |
|---|---:|---|
| `search/d972_idx3_arithmetic_producer_v2.py` | 52,173 | `b41a841695243548b12f7127aebcdddffbc22ba054c3ab68fbac8a579194ef2e` |
| `search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json` | 249,817 | `1fca084f396605a8755534d19412a47f60af76406ca01a2ef99bc0c06f00e7d9` |
| `search/certs/d972_idx3_arithmetic_execution_manifest_v2_20260823.json` | 1,317 | `c87efd18ca3fe7c8870d302e687a1e6c2cd8aa261fa5b3774c2709fbc1946975` |

```text
python -B search/d972_idx3_arithmetic_producer_v2.py --selftest-only
D972_IDX3_ARITHMETIC_PRODUCER_V2_SELFTEST_PASS

python -B search/d972_idx3_arithmetic_producer_v2.py
{"status":"BLOCKED_UNKNOWN_ARITHMETIC_SELECTION",...,"normal_index3":1,"nonnormal_index3":12,"component_survivors":6,"cc_survivors_after_components":2,...}
```

通常生成を 2 回実行し、receipt/manifest の SHA256 は同一だった。manifest 内の receipt/script hashes と実ファイルも一致した。実行は local Python のみで、network、git、GHA、es7ops は不使用。current checker/crosscheck source/output は読まず import していない。共有 `sol/sol_reply_159_iv.md` は変更していない。

