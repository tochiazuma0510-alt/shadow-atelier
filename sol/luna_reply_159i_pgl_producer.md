# 159i PΓL(2,8) independent window — producer report

## 結論

事前登録を実行前に固定し、その仕様どおり `PΓL(2,8)` の独立交叉窓を全走した。producer 観測は

`PGL28_INDEPENDENT_WINDOW_SURVIVES`

である。component 3,024 候補と joined 489,888 候補を全て勘定し、972 個の既存 `GT(M)` target は全て生存した。各 target の fibre は一様に 9、従って source `GT(K_PGammaL)` は 8,748 rows である。ただし本便は producer-only であり、独立 checker 前は `cross_checked=false`、Lean 証明書がないため `verified=false` である。

## 1. 実行前の事前登録

`search/certs/pgl28_independent_window_preregistration_v1_20260823.json` を producer 実装・実行より先に固定した。そこでは次を凍結した。

- `FRAME=B3_GENTLE`、`DIR=SURVIVAL_TEST_IN_STRICT_INDEPENDENT_INTERSECTION`。
- `PΓL(2,8) -> PSL(2,8)` の自然全射を仮定しない。`K_PGammaL=M∩N_E` は PSL lift ではなく independent intersection である。
- `F_8=F_2[a]/(a^3+a+1)`、基底 `(1,a,a^2)`、bit integer encoding、projective points の順序、Frobenius `z -> z^2`。
- `(S,T)` は projective permutation image tuple の辞書式順で、全 order-2/order-3 pair から最初の admissible pair を選ぶ。relaxation/orbit sampling はしない。
- theta/tau、`B3` stability、`Core_B3` を marking gate とし、失敗時は旧 ratio/cost を使わず停止する。
- component 3,024、joined 489,888、raw 39,998,375,424 の全宇宙、`CLAIM-COVER-1`、controls/mutants、終端 token。
- 算術予言は `NONE`。settled-only/arithmetic subset/random/early-stop は禁止。

事前登録は 6,913 bytes、SHA-256
`b9e6d0b7d1ad69618c7874ed24b09f1a2477c89d006dd1cc7aa45a16030b04ef`。

## 2. exact marking と B3 stability

凍結した point order 上の zero-based image tuple で、order-2 候補 63、order-3 候補 224、全 pair 14,112 の辞書式 universe を作った。最初の admissible pair は prefix 60 pair の完全検査後に得た。

- `S`: PGL matrix `[[1,1],[0,1]]`、Frobenius exponent 0、images
  `[0,2,1,4,3,6,5,8,7]`。
- `T`: PGL matrix `[[0,1],[6,7]]` の後に Frobenius exponent 2、images
  `[1,3,2,0,8,4,6,7,5]`。
- `ord(S)=2`, `ord(T)=3`, `ord(W=S*T^-1)=9`, `ord(X=W^2)=9`。
- `Y=S^-1 X S=T^-1 X T`、`Z=T^-2 X T^2`、`Z*Y*X=1`、`(T^-1 S)^2=Y`。
- `|<S,T>|=|<X,Y>|=1,512`。

theta は `S` による内部共役で `(X,Y)->(Y,X)`、tau は `T` による内部共役で `(X,Y)->(Y,Z)` となる。従って marked kernel は `B3`-stable で、`Core_B3(N_E)=N_E`。marked-stability failure は起きず、事前登録した strictness/cost を再計算する必要はなかった。

全 1,512 semilinear elements の Frobenius exponent law を 1,512² 個の積で検査した。derived subgroup は `[X,Y]` の normal closure から独立に構成して 504 elements となり、Frobenius exponent 0 の PGL/PSL subgroup と elementwise に一致した。

## 3. strict independent intersection

target quotient は accepted/cross-checked roster の `G9 x PSL(2,8)`、order 1,469,664 である。新しい `E=PΓL(2,8)` との非自明共通商はない。

- `E'=PSL(2,8)`、`E/E'=C3`。`PSL` は `E` の subgroup であって quotient ではない。
- `|G9|=2916`, `|G9'|=729` なので `G9^ab` の order は 4、従って target に `C3` quotient はない。
- target から `E` への全射もない。direct PSL factor の非自明像は socle PSL であり、その centralizer は `E` で自明、可解な G9 factor だけでは non-solvable `E` を全射できない。

従って joint image は直積

`(G9 x PSL(2,8)) x PΓL(2,8)`

であり、exact 数値は次である。

| quantity | exact value |
|---|---:|
| `[M_F2:(K_PGammaL)_F2]` | 1,512 |
| `|F2/(K_PGammaL)_F2|` | 2,222,131,968 |
| raw Cartesian (`18 * joint image`) | 39,998,375,424 |
| component candidate cost | 3,024 |
| joined candidate cost | 489,888 |

## 4. component / joined 全走

`E'=PSL(2,8)` の全 504 個の `f` と charming residues
`m in {0,2,3,5,6,8}` の全組を、H10 → H11 → exact generation の排他的順で評価した。

| component stage | count |
|---|---:|
| H10 fail | 2,640 |
| H11 fail | 330 |
| generation fail | 0 |
| pass | 54 |
| total | 3,024 |

各 `m` で `440 / 55 / 0 / 9`、すなわち component pass は一様に 9 である。

accepted/cross-checked `GT(M)` target roster は各 `m mod 9` に 162 rows、計 972 rows である。各 target と全 504 component `f` を同じ `m` で結合した全 489,888 候補の結果は次である。

| joined stage | count |
|---|---:|
| H10 fail | 427,680 |
| H11 fail | 53,460 |
| generation fail | 0 |
| pass / source rows | 8,748 |
| total | 489,888 |

fibre-size histogram は `{9:972}`、dead target は 0。component stream、joined stream、972-entry fibre vector は canonical SHA-256 とともに receipt に materialize した。raw 39,998,375,424 members は exact direct-product factorization で全数 accounting しており、settled filter、arithmetic subset filter、early stop は使っていない。

この陽性結果には算術予言を使っていない。また `PΓL/PSL` の幾何的 `C3` 層が、159i の IDX3/Kummer 候補の算術的 3 次体と一致するとは本 receipt だけでは言えない。従って IDX3 linkage の同定や Ihara image は昇格しない。

## 5. artifacts と再現

再現コマンド:

```powershell
python search/pgl28_independent_window_producer_v1.py
```

| artifact | bytes | SHA-256 |
|---|---:|---|
| `search/certs/pgl28_independent_window_preregistration_v1_20260823.json` | 6,913 | `b9e6d0b7d1ad69618c7874ed24b09f1a2477c89d006dd1cc7aa45a16030b04ef` |
| `search/pgl28_independent_window_producer_v1.py` | 27,672 | `77c05b1d1f45132f85faad2680aed11fe31419c31997003aaf65087783d75579` |
| `search/certs/pgl28_independent_window_receipt_v1_20260823.json` | 64,765 | `04c1232ebc89bb027fa72c0bc1db036e6c13dfbd6712fa761c9520a7849ccdb4` |
| `search/certs/pgl28_independent_window_execution_manifest_v1_20260823.json` | 2,107 | `f998c0e78e05fac5cbc69c5a29725369164cc25a108d0c98bc409e651ebbca77` |

独立 checker の first missing datum は
`INDEPENDENT_CHECKER_REPLAY_OF_GROUP_MARKING_CORE_COMPONENT_AND_JOINED_CENSUS`。
checker は producer/helper を import/inspection せず、GF8/semilinear group、lex prefix、theta/tau/core、Goursat typing、3,024/489,888 census と stream/fibre digests を再演する必要がある。

