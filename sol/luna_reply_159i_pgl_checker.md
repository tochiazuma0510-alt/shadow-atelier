# Luna 返書 159i — PΓL(2,8) independent-window 独立照合

日付: 2026-08-23  
役割: independent checker（producer/checker author firewall）  
結論: **PASS / cross-checked / not Lean-verified**  
terminal: `PGL28_INDEPENDENT_WINDOW_SURVIVES`

## 1. firewall と入力 pin

`search/pgl28_independent_window_producer_v1.py`、producer helper、producer report は開かず、import もしていない。PΓL producer 由来で読んだものは、委嘱で許可された immutable receipt と manifest のみである。

- preregistration: 6,913 B, SHA-256 `b9e6d0b7d1ad69618c7874ed24b09f1a2477c89d006dd1cc7aa45a16030b04ef`
- producer receipt: 64,765 B, SHA-256 `04c1232ebc89bb027fa72c0bc1db036e6c13dfbd6712fa761c9520a7849ccdb4`
- execution manifest: 2,107 B, SHA-256 `f998c0e78e05fac5cbc69c5a29725369164cc25a108d0c98bc409e651ebbca77`
- 972-row target preflight: 887,124 B, SHA-256 `c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2`
- K9 certificate: 173,224 B, SHA-256 `ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e`
- 159i mail: 3,592 B, SHA-256 `4ca94abaa37a4c4d73236445b1974f0f9ecb78b2a9a5f94e485d77628d89d49b`

## 2. 独立再構成

checker は helper を共有せず、次を最初から再構成した。

1. `F2[a]/(a^3+a+1)` の加法・乗法・逆元表。`a^2=4`, `a^3=a+1=3`、全閉性・全非零逆元が PASS。
2. 正規化した 2×2 行列から PGL 504 元、Frobenius `z -> z^2` の 3 coset から PΓL 1,512 元を構成。1,512² = 2,286,144 積の closure を全検査した。coset size は `(504,504,504)`。
3. `(S image tuple,T image tuple)` の凍結 lex 順を全順序として order-2 元 63、order-3 元 224、計 14,112 pair を定義。prefix 60 pair を通した最初の admissible marking は receipt と byte-level datum まで一致した。`ord(S,T,W,X,Y,Z,w2)=(2,3,9,9,9,9,9)`、`<S,T>=<X,Y>=PΓL`。
4. 独自 seed `[S,T]` の normal closure から derived subgroup 504 元を得て、Frobenius exponent-zero fibre と完全一致した。PSL 内の conjugacy-class sizes は `1,56,56,56,56,63,72,72,72`。全非自明 class の normal closure は 504、非自明 commutator の normal closure も 504 なので、この具体的 PSL copy は simple かつ perfect。`C_E(PSL)=1` も全元走査で確定した。

producer の `derived_normal_generator_conjugacy_orbit_size=56` は、checker の主 seed `[S,T]` の orbit 168 とは seed が異なる。checker は別途 56-class を独立に見つけ、その E-normal closure が 504 であることを照合したため不一致ではない。

## 3. B3 stability・core・型裁定

- `theta=Ad(S)` は `(X,Y)->(Y,X)`、`tau=Ad(T)` は `(X,Y)->(Y,Z)`。いずれも full marked E の inner automorphism。
- よって marked kernel は B3-stable、`Core_B3(N_E)=N_E`。旧 cost は有効。
- **PΓL→PSL の自然全射はない**。もし全射なら order-3 kernel は PSL と可換するが、全走査で `C_E(PSL)=1`。
- E の非自明 quotient type は `C3` と E。target `G9 x PSL` は `|G9|=2916`, `|G9'|=729` より abelianization order 4 で C3 quotient を持たない。また G9 は `2916=2^2*3^6` より solvable、E 内の solvable normal image は trivial なので E quotient も持たない。したがって target quotient と E に非自明 common quotient はなく、independent joint image は direct product。
- 数値再計算: target F2 quotient `1,469,664`; source `2,222,131,968`; ratio `1,512`; raw Cartesian `39,998,375,424`。

## 4. component / joined full census

paper product の GAP reversal を checker 内で独立実装し、exclusive order `H10,H11,GEN` で derived 504 元 × charming residues 6 を全走査した。

| census | total | H10_FAIL | H11_FAIL | GEN_FAIL | PASS |
|---|---:|---:|---:|---:|---:|
| component | 3,024 | 2,640 | 330 | 0 | 54 |
| joined | 489,888 | 427,680 | 53,460 | 0 | 8,748 |

- 各 residue `0,2,3,5,6,8`: component `(440,55,0,9)`、target 162、joined PASS 1,458。
- H10/H11 を通った 54 component 全件で projection ではなく `<X^(2m+1), f Y^(2m+1) f^-1>` の **full E order 1,512** を検査した。
- receipt の 54-row component PASS roster（matrix、Frobenius exponent、image tuple、ID）と完全一致。
- target roster 972 行を全使用し、各行について derived 504 元を展開。全 972 target が survival、各 fibre は一様に 9。
- target-roster digest: `6dfac1f00a9d82150d018bf273f6dad47700b283ef0d51dbce2b6de9213d0962`
- fibre-vector digest: `ab0abb1081905286947c705b8b92e114606d09cbc44fac56baa336e62b86ca6f`
- checker 独自 canonical stream digest: component `f525b5af79674c5d025b9c78bdd562d9f71b31264f974e783fed180cd203920c`; joined `2447d82d027b239c5bcae33bba8bc6ed18168afe017bfca5b1f359d79e5cee2d`。これは checker schema と明記し、producer stream digest と同一 schema だとは主張しない。

## 5. destructive controls

全て reject。

- pretend `PΓL→PSL`: trivial-centralizer/kernel argument で reject。
- reverse composition: frozen `W` image が変化して reject。
- Frobenius coset 1 個欠落: 1,008 ≠ 1,512 で reject。
- projection-only generation: full-E generation-check count 54 を要求して reject。
- settled-only: 54 ≠ 972 target で reject。
- core failure 後の旧 ratio/cost: synthetic core-fail は `PGL28_CORE_OR_STRICTNESS_CHANGED_STOP` を返し、ratio/component/joined cost を全て null にして reject。

## 6. artifact と再現

再現コマンド:

```powershell
python crosscheck/check_pgl28_independent_window_v1.py
```

最終出力:

- checker `crosscheck/check_pgl28_independent_window_v1.py`: 38,519 B, SHA-256 `55a88b4cadbd4121745b1495e693f1d544221a5373388985dc5a42f10c5e1f82`
- verdict `crosscheck/verdicts/pgl28_independent_window_v1_20260823.json`: 4,822 B, SHA-256 `401bdbc7a7b34c49e7217e997e72af4ec7dd6db3eccb09bd1ad8f265bc61e91a`
- command terminal: `PGL28_INDEPENDENT_WINDOW_SURVIVES`; `status=PASS cross_checked=true verified=false`

determinism repair: measured wall time を immutable verdict から除き、stable な Python version pin のみを `runtime_environment` に残した。同じ full replay を連続 2 回実行し、両回とも verdict が **4,822 B / SHA-256 `401bdbc7a7b34c49e7217e997e72af4ec7dd6db3eccb09bd1ad8f265bc61e91a`** で byte-identical であることを fail-closed に確認した。

## 7. 裁定可能な結論と scope

この **一つの preregistered PΓL(2,8) independent-intersection window** は cross-checked survival: `972/972` target、fibre size は全て 9。これは PSL lift ではなく、算術予言、Ihara image、B4/genuine、第二窓 `[16,6,1]`、Lean verification を含まない。
