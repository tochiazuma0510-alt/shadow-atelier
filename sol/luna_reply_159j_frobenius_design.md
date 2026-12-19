# 便 159j 発注 1 — joint marked Frobenius 行の在庫監査・再型付け・事前登録 v1

日付: 2026-08-23。対象は発注 1 のみ。main Sol reply、git、GHA、es7ops は変更・実行していない。

## 0. 終端

**PREPRODUCTION を凍結し、算術実行は停止した。観測行は 0 行である。**

```text
IDX3-JFROB-NOT_RUN_P5_U0_EQ_US4_UNCONFIRMED
```

在庫監査の結論は二段に分かれる。

1. S4/PSL(2,8) 窓の exact degree-9 defining polynomial は在庫にある。したがって「定義多項式そのものが無い」は誤りである。
2. しかし、その分解体の根を凍結済み GF(8) semilinear marking に結ぶ **marked arithmetic number-field pin / cubic resolvent orientation** は無い。ゆえに `PΓL(2,8)/PSL(2,8)=C3` の非零二コセットを 1 と 2 に向き付けた observed coset は作れない。しかも workshop §6 の TYPE-ODD 後、この商は linkage ではなく even な非 linkage control にすぎない。

正しい odd linkage は S4 窓の `S3/mu3` Kummer 座標である。その production の最初の未充足前件は exact P5 `u0=uS4` である。既存 P5′ は生成される巡回部分群の一致を unit exponent まで述べるだけで、代表元等号を明示的に主張しない。従って workshop §6.4 の `[u0^-1]_3=[2]` を S4 observed row として閉じたとは扱わない。さらに `zeta9/zeta3` embedding、正規化単元 `c`、canonical D972 row、base-change/conjugation 図式も未固定である。

## 1. FULL mail と必須 retyping の受領

mail を全節、先頭から末尾まで読んだ。指定された §17 と arithmetic datum、所在表、関連 cert/notes も照合した。

| input | bytes | SHA256 | 用途 |
|---|---:|---|---|
| `ops/inbox_codex/sol_task_159j_frobenius_lins_next.txt` | 2,882 | `0598357052cdbffb549a31cae8905f698023e610473187a83da6ab13688360db` | 発注正本 |
| `sol/sol_reply_159_iv.md` | 138,446 | `4ee6e6ff8b99d00444a66a51b3d9d733577f96b19ca89915af85e340cc57be03` | §17.3 の五要素と 0 observed rows |
| `scratchpad/d972_idx3_arith_datum_independent_v1.md` | 25,422 | `67ccbe9fcdf00da01cc185b11b1a6f06be5d04fcdf0f59d891e224dd3a236bb6` | workshop retyping。現行正本は旧本文 + §6 |
| `docs/所在と能力.md` | 5,238 | `d83fae73df8c6de658c8f78f9a4861fc8d474b5e0ee4473a131cdb40ed65cb6c` | 道具・所在監査 |

作業開始時点で「将来の retyping」とされていた §6 は、この turn 中に上記 arithmetic datum に追記されて到着した。hash/bytes を取り直し、ファイル全体を再読したうえで設計へ取り込んだ。従って `WAITING_RETYPE` ではない。現在の停止理由は retyping 後の arithmetic source/marking 欠品である。

## 2. inventory-first audit

`docs/`, `sol/`, `provenance/`, `scratchpad/`, `ops/`, `search/`, `crosscheck/`, `certificates/` の accessible な source/cert を、設計に先立って横断した。検索族ごとの accessible hit は exact model coefficients 4、S4 arithmetic/9T27/u0 197、constant-field/cyclic-cubic/PΓL quotient 22、splitting-field/resolvent/defining-polynomial 59。全 hit の意味を source pin として読み分けた結果は次である。

### 2.1 見つかった arithmetic-computable exact model

`search/probe/wac_v1/u_meas_uloc_fire2.py` と `docs/notes/u_meas_m3_caseb_v1_addendum_p7p13.md` に、同じ exact model がある。

\[
C:\ y^2=(x^3-x/5)^2-512/421875,\qquad \theta=y+(x^3-x/5),
\]

\[
t=\frac32+\frac{192375}{512}\theta+\frac{2278125}{512}x^2\theta
 +\frac{170859375}{1024}x\theta^2+\frac{1423828125}{2048}\theta^3.
\]

したがって

\[
N_T(x)=\operatorname{Norm}_{\mathbf Q(C)/\mathbf Q(x)}(t-T)
      =(A(x)-T)^2-B(x)^2\bigl((x^3-x/5)^2-512/421875\bigr)
\]

という degree-9 polynomial を good `(p,t0)` で exact に還元し、9 根作用の factor degrees/cycle type を観測することは算術的に計算可能である。C1′/P5′ package はこの exact model と PSL(2,8)/PΓL(2,8) finite monodromy window を結ぶ。

主要 pin は次である。

| source | bytes | SHA256 |
|---|---:|---|
| `search/probe/wac_v1/u_meas_uloc_fire2.py` | 9,444 | `a05b41915415cf124667988a90f1b8d55643e547a7bee376a7525a39b7f40411` |
| `docs/notes/u_meas_m3_caseb_v1_addendum_p7p13.md` | 38,622 | `3a150f7412a42818afc7ebe96f135be108811a2e4e6d285bc7a2dd01dcc16710` |
| `search/certs/u_meas_uloc_v2_20260731.json` | 3,848 | `712361ad3eeef21cb927404a8fbf8d8c8304ce860d0a181c0d72c415284b4f20` |
| `docs/notes/c1prime_s4_p5prime_closure_v2.md` | 8,155 | `3ce5f53923c63c20de95c5f5d36377457918ab5a7aa5ebb277de09a76e764bfc` |
| `search/certs/c1prime_s4_p5prime_v2_20260813.json` | 4,809 | `4acf635b508abf84c22b072e22f90fd0c530f32ff14798a90345452b22ff9b52` |

### 2.2 見つからなかった arithmetic marking

次は見つからなかった。

- good-prime set と一緒に認証された number-field specialization/splitting field;
- その根ラベルと凍結 GF(8) projective-point marking の同型;
- `PΓL/PSL=C3` の非零元を 1/2 に向き付ける marked cubic resolvent または同等写像;
- factor degrees から非零 exponent 1 と 2 を区別する per-prime witness。

この旧要求に対する exact blocker 名は

```text
IDX3-JFROB-MISSING-MARKED-S4-C3-RESOLVENT-ORIENTATION
```

である。これは「finite quotient が無い」ではなく、「finite quotient を arithmetic number-field と marked に同一視する pin が無い」である。

一時 selftest/mutant の permission-denied directory 3 本は authoritative source ではなく、監査除外を preregistration に明記した。paper PDF/image と run log/binary cache も source pin 探索から除外した。外部論文の式は本設計に一つも使用していないため、照合対象となる PDF page image は 0 枚である。上の式は pin 済み repository exact model の定義である。

### 2.3 finite group data で読める範囲

有限 9 点作用を独立に列挙すると、`PΓL/PSL` exponent 0 と非零二コセットの cycle-type support は次である。

| finite coset | cycle types |
|---|---|
| PSL / exponent 0 | `1^9`, `2^4 1`, `3^3`, `7 1^2`, `9` |
| outer / exponent 1 | `3^2 1^3`, `6 2 1`, `9` |
| outer / exponent 2 | `3^2 1^3`, `6 2 1`, `9` |

従って good specialization の factorization は、exclusive type なら inner/outer-nonzero の 1 bit を与えられる。しかし 9-cycle は三コセットで曖昧、非零 1/2 は cycle type では区別不能である。これは finite group-theoretic lookup であって arithmetic splitting-field pin ではない。実行は本便では `NOT_RUN` とした。

## 3. TYPE-ODD 後の正しい row

workshop §6.1–6.3 の型訂正を採る。

- `Phi_PGL_PSL : G_Q -> C3` は trivial coefficients の準同型で、複素共役に対して even。linkage へ使用禁止。
- D972 の `k mod 3` は `mu3`-valued cocycle で、複素共役に対して odd。
- 正しい S4 側座標 `Psi` も odd で、`L0=Q(zeta3)` へ制限して初めて `Z/3` 値を持つ。
- 共通体の型は非立方 beta に対する `Q(zeta3,cuberoot(beta))/Q` の `S3`。三次非正規部分体は `Q(cuberoot(beta))`。

要求図式は最低限次を可換にしなければならない。

```text
G_Q  --------------------------->  S3
 | res                              | restrict to A3
 v                                  v
G_Q(zeta3)  -- (Psi, K3) ------->  A3 = C3

complex conjugation: sigma |-> c sigma c^-1
odd coordinates:      a     |-> -a
embedding flip:       zeta3  |-> zeta3^-1
```

`p=1 mod 3` でのみ restricted exponent を比較する。本事前登録はすべて `p=1 mod 9` とした。

### P5 と P5′ の境界

`docs/notes/c1prime_s4_p5prime_closure_v2.md` §4 と cert は

\[
\langle [u_0^{-1}]_9\rangle=\langle [u_{S4}^{-1}]_9\rangle
\]

を P5′ とし、`representative_equality_claimed=false`, `numeric_local_class_read=false` を明記する。一方、workshop §6.6 P-b は exact P5 `u0=uS4` を unconfirmed としている。この conservative boundary を維持した。従って

\[
u_0^{-1}=-3^6 5^9 2^{-8}\quad\Longrightarrow\quad [u_0^{-1}]_3=[2]
\]

という scalar factorization 自体は再現できても、それを **S4 observed `Psi` row** として昇格しない。§6.4 は `CONDITIONAL_ONLY_NOT_CLOSED` である。

## 4. frozen row schema

§17.3 の五要素をそのまま必須欄にし、TYPE-ODD の sixth typed payload を第 3 欄へ追加した。

1. **prime / embedding**: `p`, good-prime proof, prime of `Q(zeta9)`, least primitive root `g`, `zeta9 -> g^((p-1)/9)`, `zeta3=zeta9^3`, arithmetic Frobenius direction。
2. **observed D972 k**: raw Kummer exponent `e9`, `c in (Z/9)^x`, `k=(1/2)c e9 mod9`, canonical D972 key/row id, independent source/replay。
3. **observed arithmetic PΓL/PSL coset**: specialization/field pin, factor pattern/cycle type, `zero/nonzero/ambiguous`, oriented exponent and resolvent witness。**role は `NON_LINKAGE_CONTROL_ONLY`**。
4. **total restriction/conventions**: D972 restriction、S4 odd restriction、unit exponent/conjugator、NN-09/NN-12 membership。
5. **Q ↔ Q(zeta3) diagram**: Q, `L0`, common S3 field, nonnormal cubic, restriction arrows, conjugation and embedding-flip checks。

TYPE-ODD extension は、authenticated P5/equivalent source、S4 window の explicit S3 quotient map、Q 上の `identity/order-3/transposition` class、`L0` 上の exponent、`zeta3` sign、D972 `k mod3` 比較を必須にする。

全 observation 欄は null/empty のまま凍結した。prediction を observed 欄へ転記すること、`PΓL/PSL` even bit を `Psi` として使うこと、scalar `[2]^7` を canonical D972 row と呼ぶことは fail-close である。

## 5. preregistered primes と beta 予測

規約は arithmetic Frobenius、least primitive root `g`、`zeta9=g^((p-1)/9)`、

\[
\beta^{(p-1)/9}=\zeta_9^{e_\beta}\pmod p,\qquad 0\le e_\beta<9
\]

である。次表は **予測だけ**であり、実観測ではない。`e2^7` は prior scalar `[2]^7` の比較欄である。

| p | g | zeta9 | e2 | e2^7 | e3 | e2 mod3 | e3 mod3 | mod3 oriented diff | sign-free 0/nonzero diff |
|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 19 | 2 | 4 | 1 | 7 | 4 | 1 | 1 | no | no |
| 37 | 2 | 16 | 1 | 7 | 8 | 1 | 2 | yes | no |
| 73 | 5 | 2 | 8 | 2 | 6 | 2 | 0 | yes | yes |
| 109 | 6 | 16 | 3 | 3 | 7 | 0 | 1 | yes | yes |
| 127 | 3 | 22 | 0 | 0 | 1 | 0 | 1 | yes | yes |
| 163 | 2 | 40 | 1 | 7 | 2 | 1 | 2 | yes | no |
| 181 | 2 | 43 | 1 | 7 | 2 | 1 | 2 | yes | no |
| 199 | 3 | 175 | 7 | 4 | 1 | 1 | 1 | no | no |
| 271 | 6 | 258 | 1 | 7 | 0 | 1 | 0 | yes | yes |
| 307 | 5 | 287 | 3 | 3 | 0 | 0 | 0 | no | no |
| 379 | 2 | 180 | 1 | 7 | 2 | 1 | 2 | yes | no |
| 397 | 5 | 79 | 0 | 0 | 2 | 0 | 2 | yes | yes |

集計は full mod9 が 12/12、oriented mod3 が 9/12、sign-free zero/nonzero が 5/12 (`73,109,127,271,397`) である。`7=1 mod3` なので `[2]^7` と `[2]` は corrected linkage では同じ予測を持つ。

### 必要行数

- **条件付き 0 行 shortcut**: exact P5 が閉じれば、conditional `[u0^-1]_3=[2]` は subgroup-level で beta 2 と beta 3 を Frobenius 新規行なしに分ける。しかし P5 未確認なので現時点では使用不可。
- **最小 1 observed row**: source/marking gates が全部閉じた後、上の sign-free 五素数の一つで odd `Psi` の zero/nonzero を一行 exact 観測できれば二仮説を区別できる。
- **robust 3 observed rows**: `73,109,127` を推奨する。beta2-nonzero/beta3-zero の向きと、その逆向きを最低一つずつ含む。これは統計的多数決ではなく、全行 exact match を要求する冗長性である。一行でも両仮説と不一致なら STOP。
- **NN-09/NN-12 canonical selection**: subgroup beta を区別するだけでは足りない。候補と sign/unit/conjugator の対応が pin されるまで exact minimum は UNKNOWN。向き付け後の robust target は nonzero oriented rows 2 本 + zero canary 1 本。

## 6. NOT_RUN gates

最初の gate G1 で停止した。後続を走らせていない。

| gate | required | current |
|---|---|---|
| G1 | exact P5 `u0=uS4` または representative-level equivalent | `FAIL_UNCONFIRMED` |
| G2 | `zeta9/zeta3`, arithmetic Frobenius, `c`, unit/conjugator | `NOT_RUN` |
| G3 | S4 odd S3/Kummer quotient + `Q(zeta3)` restriction | `NOT_RUN` |
| G4 | same Frobenius の canonical observed D972 k/key/row | `NOT_RUN` |
| G5 | base-change/conjugation diagram | `NOT_RUN` |
| G6 | even PΓL/PSL control と odd linkage の型分離 | preregistered fail-close |
| G7 | prediction/observation firewall | preregistered fail-close |

producer/checker/run id/commit SHA はすべて null、observed rows は `[]`、`cross_checked=false`, `verified=false` である。

## 7. STRUCT-STOP-1661 の推奨観測文言

本発注の arithmetic selection へ流用しない。記帳するなら次の一文に限定する。

> `STRUCT-STOP-1661` は、登録された split affine `[16,6,1]` family の order-compatible marked lift 512 組について full extension を生成する組が 0 だったという cross-checked finite observation である。これは `DIES`、算術非存在、IDX3 選択、または 648 promotion を意味しない。

## 8. 納品物と再現監査

| artifact | bytes | SHA256 | status |
|---|---:|---|---|
| `search/certs/d972_joint_marked_frobenius_preregistration_v1_20260823.json` | 21,336 | `449a0eec372cbafa7c7cfb8806fcaa7febddfe25ff16b560f667f9ce7b1f5980` | frozen preproduction |
| `search/certs/d972_joint_marked_frobenius_execution_manifest_v1_20260823.json` | 2,078 | `1aac644e6eeb1a12e80e5033892e23e5384c9951c251244615479ed0dcdb78ca` | NOT_RUN |

使用した read-only audit/check は次である。

```powershell
rg -l --hidden --glob '!papers/**' --glob '!scratchpad/*.pdf' --glob '!scratchpad/*.png' --glob '!**/*.log' --glob '!ci/**' -e '<query-family>' docs sol provenance scratchpad ops search crosscheck certificates
Get-FileHash -Algorithm SHA256 -LiteralPath <pin>
Get-Content -Raw -LiteralPath <json> | ConvertFrom-Json
@'<BigInt primitive-root/residue-symbol checker>'@ | node
@'<finite PGL coset cycle-type enumeration using the producer definitions>'@ | python -
```

Node checker の 12 行は JSON/上表と完全一致した。二 JSON は `ConvertFrom-Json` に通り、preregistration は primes 12 / observed 0 / gates 9、manifest は `status=NOT_RUN` / observed 0 を返した。一時検算ファイルは repository に作っていない。

```text
CAMPAIGN_STATUS: JOINT-MARKED-FROBENIUS PREPRODUCTION_FROZEN / NOT_RUN / OBSERVED_ROWS=0
CAMPAIGN_STATUS: ORIGINAL PGL/PSL NUMBER-FIELD PIN ABSENT AND TYPE-EVEN NON-LINKAGE
CAMPAIGN_STATUS: CORRECTED ODD-S3 LANE BLOCKED AT EXACT P5, THEN EMBEDDING/NORMALIZATION/ROW MARKING
```
