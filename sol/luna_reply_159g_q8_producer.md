# Luna 返書 159g-Q8 producer — `K_Q=M∩N_Q` joint marked quotient / all-GT receipt

日付: 2026-08-23  
役割: **producer のみ**（checker 非共有）

## 0. 結論

`K_Q=M∩N_Q=K^(9)∩N_S4∩N_Q` の欠品だった
`JOINT_MARKED_K_Q_QUOTIENT_AND_ALL_GT_K_Q_CERTIFICATE` を構成し、全 B3 predicate と
`R_(K_Q,M)` を producer 側で完全会計した。producer observation は

`B3_SURVIVES_IN_NAMED_K`

である。全 `GT(K_Q)` 1,944 行は `GT(M)` 972 target を各 2 元で覆う。ただし、本便は
producer 証明書のみで、独立 checker は未実行である。したがって正式 terminal は

`UNKNOWN_PENDING_INDEPENDENT_CHECKER`

とし、`cross_checked=false`, `verified=false` のままとした。B3 証人型・genuine・B4 outcome・全 refinement
生存・IDX3/648 promotion には一切昇格していない。

## 1. joint marked quotient

Q8 は Week-3 の固定 marking

\[
x\mapsto i,\qquad y\mapsto j
\]

を用いた。`G9` と `Q8` はこの marked `x,y` による同一の `C2^2` 商を共有するため、
直積ではなく

\[
J_Q=G_9\times_{C_2^2}Q_8
\]

である。producer は `D9^3` 座標と signed quaternion の積表からこれを直接構成し、次を有限列挙で閉じた。

| datum | value |
|---|---:|
| coordinate universe `J_Q` | 5,832 |
| marked `x,y` の生成像 | 5,832 |
| `G9` / `Q8` 射影 | 2,916 / 8 |
| `ord(x),ord(y)` | 36 / 36 |
| `[J_Q,J_Q]` | `(C9)^3×{±1}` |
| derived order / abelianization order | 1,458 / 4 |
| `J_Q→G9` kernel / strict ratio | 2 / **2** |

derived は `[x,y]` の正規閉包を実際に生成し、予想座標
`(all three D9 reflections zero)×{±1}` 1,458 元と集合等しいことを確認した。

`PSL(2,8)` との結合は、solvable `J_Q` と nonabelian-simple/perfect `PSL(2,8)` に非自明な
共通商が無いことから split roof になる。よって

\[
F_2/(K_Q)_{F_2}\cong J_Q\times PSL(2,8),\qquad
|F_2/(K_Q)_{F_2}|=5,832\cdot504=2,939,328.
\]

target の `F2/M_F2` は 1,469,664 なので、F2 真細分の比は厳密に **2** である。

## 2. full predicate と raw 会計

Q8 成分は 8 候補全件を直接再計算し、`h10_fail=0`, `h11_fail=4`, `generation_fail=0`,
4 pass（`m=0,1,2,3` で `f=1,-1,-1,1`）を `certificates/1a.v2.json` と一致させた。

`K9` 全 108 行と Q8 全 4 pass を `m mod gcd(18,4)=2` で CRT 結合すると `GT(J_Q)` は
216 行となる。**216 行すべて**について modified marked generators の生成部分群を計算し、
全ての位数が 5,832 であることを確認した。`G9` 各行への reduction fibre は一様 2。

S4/PSL 成分は `settled54` を membership filter に使わず、`certificates/S4.v2.json` の
**3,024 個の `generation_detail` 全件**から full predicate の 54 pass を取り出した。
`settled54` はその 54 行との ordered-equality 較正にのみ使った。

| account | value |
|---|---:|
| `K_ord` | 36 |
| raw `Z/36 × F2/(K_Q)_F2` | **105,815,808** |
| charming candidates（predicate 内部） | 17,635,968 |
| `GT(J_Q)` | 216 |
| all `GT(K_Q)` | **1,944** |
| evaluated reductions | **1,944** |
| all `GT(M)` targets | **972** |
| fibre histogram | **`{2: 972}`** |

raw 105,815,808 は

\[
36\cdot(5,832\cdot504)=105,815,808
\]

の exact quotient factorization により全件を会計した。raw の途中打切り、word cap、settled-only filter、
GT roster 構成後の charming post-filter はいずれも 0。charming は Def. 3.1 の predicate 内部で評価した。

target roster は full S4 predicate から再構成し、受理済み K36 receipt の 972 target と同一であることを
確認した。target digest も `6dfac1f0...` と一致した。

## 3. `CLAIM-COVER-1` / digest

| object | SHA256 |
|---|---|
| `BRIDGE_DIGEST` | `1bd41c1ab84590677aa0079b43c2f739f7c9d95d8c5bb63c51b8a3aec2f482a1` |
| marked joint certificate | `14238f57ee5601765c0d4657707ffa3bdeef0ad92c402cdae8722a7ff0936b05` |
| 216-row joint GT roster | `66f75db6fc8f6848baf20c79aaffbc128d5223b6f97e75a3e6cbee327bad5ecb` |
| 1,944-row source roster | `8b938371b7beaf070bbc7dc0c4acce538de3ab4c1ae7dd4b083b5d243a905816` |
| 972-row target roster | `6dfac1f00a9d82150d018bf273f6dad47700b283ef0d51dbce2b6de9213d0962` |
| reduction pairs | `d755a8def2dc4ab63750f8733e4149f0adfe0b3c221b93686be79fb7df398f26` |
| fibre vector | `014db6aaa370572ee86fee68bb3ead1e4d2b33ab5f023f934f4877ee6f1cf7eb` |
| split-roof proof object | `bda6df6d90727d58407655030bb6d040b4b9b0a6c5609cc2be6703293dbc39ec` |
| full-predicate account | `3c4ca246eecf5ad1cb4bb1e36f812451936aa216a5db95ac883f3bc8b8b2df93` |

`CLAIM-COVER-1` は raw 105,815,808、source 1,944、target 972、reduction 1,944、fibre entries 1,944 を
同一 receipt に結縛する。first missing datum は次の 1 件だけである。

`INDEPENDENT_CHECKER_REPLAY_OF_JOINT_MARKED_QUOTIENT_FULL_PREDICATE_AND_FIBRE_VECTOR`

## 4. controls / mutants

producer 内で identity/nonidentity positive、Q8 8 候補、joint marked generation、derived normal closure、216 onto、
source omission/duplicate、target/reduction key flip、settled mix、charming post-filter、`m→m+36`、`f_Q→f_Q x^4`
を試験した。

主な破壊的 mutant は次のとおり。

- `G9×Q8` 直積化: 23,328 となり、正しい fibre product 5,832 に一致せず拒否。
- common `C2^2` compatibility の削除: marked subgroup と coordinate universe の集合等式で拒否。
- Q8 の位数 8 を生成元指数と誤認する `K_ord=72`: `ord(i)=ord(j)=4` から拒否。
- Q8 の中心 sign 削除: joint order 2,916 となり拒否。

独立 checker にはこれらに加え、sigma swap、inverse/multiplication convention、paper-m shift、
charming unit/commutator drop、onto/charming 混同、settled-only を非共有実装で再生する契約を manifest に入れた。

## 5. paper image audit

数式は PDF の page image で確認した（text はページ定位のみ）。

- gentle 論文 PDF pp.11–14: Def. 3.1、(3.10)(3.11)、Prop. 3.6、Def. 3.7。
- gentle 論文 PDF p.20: reduction (3.60)。
- gentle 論文 PDF p.28: Cor. 5.4 の full-fibre criterion。
- 2405 論文 PDF pp.18–19: Thm. 4.3 の全 `GT(K^(n))` 式と Thm. 4.4 の dihedral reduction。

## 6. artifacts / rerun

| artifact | bytes | SHA256 |
|---|---:|---|
| `search/b3_gentle_q8_source_producer_v1.py` | 44,985 | `60972886555205ab80467fc0cf7d9ffb71c8dc4947987f382af5a5a2a882e71e` |
| `search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json` | 1,146,639 | `f138aba3e768e314f5f347df7fea9e0980d37878528228848d86b93f7efe0f02` |
| `search/certs/b3_gentle_q8_execution_manifest_v1_20260823.json` | 9,028 | `8ebcd08cfb5c1bbf15c90410de19728d850b04e75a92009440ca24a12a506c71` |

再実行 command:

```powershell
python search/b3_gentle_q8_source_producer_v1.py
```

実測は約 9 秒。2 回の連続再実行で receipt / manifest は上記 SHA256 に byte-stable だった。

## 7. producer/checker 分離と操作監査

checker source は 1 本も開かず、import も 0。既存 checker の path/bytes/SHA は契約 pin として
byte を hash しただけで、内容を読んでいない。checker author に渡すべき入力は次の 2 path だけである。

1. `search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json`
2. `search/certs/b3_gentle_q8_execution_manifest_v1_20260823.json`

GAP/GHA、git commit/push、workflow 変更、es7ops、Lean は 0。共有 dirty worktree は清掃せず、本便の
versioned producer / receipt / manifest / 本返書だけを新規作成した。

CAMPAIGN_STATUS: PRODUCER_COMPLETE / UNKNOWN_PENDING_INDEPENDENT_CHECKER
