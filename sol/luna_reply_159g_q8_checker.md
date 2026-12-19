# Luna reply 159g — Q8 source gate independent checker

## 0. 結論

独立照合は **PASS**。固定された一つの source

\[
K_Q=M\cap N_Q=K^{(9)}\cap N_{S4}\cap N_Q
\]

について、full Def.3.1 / Prop.3.6 / Def.3.7 を通る全 1,944 行を独立に再構成し、Prop.3.12 (3.60) により `GT(M)` の全 972 行へ直接縮約した。全 fibre はちょうど 2 本で、空 fibre はない。

- 正の一窓 token: **`B3_SURVIVES_IN_NAMED_K`**
- `B3_FAKE_FIXED_TARGET`: 発行しない（空 fibre がない）
- `B3_ALL_648_FAKE`: 発行禁止のまま（IDX3 一様性を本便では主張しない）
- generic / untyped fake token: 発行しない
- `cross_checked=true`
- **`verified=false`**（Lean 証明書ではない）

これは named finite `K_Q` における survival だけであり、arithmetic witness、genuine、B4、全 refinement、648-IDX3 のいずれにも昇格しない。

## 1. checker separation と immutable handoff

新 producer source と search-side helper は開かず、import も共有もしなかった。producer 完了後に親から渡された次の二つだけを新規 producer 入力として読んだ。

| input | bytes | SHA256 |
|---|---:|---|
| `search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json` | 1,146,639 | `f138aba3e768e314f5f347df7fea9e0980d37878528228848d86b93f7efe0f02` |
| `search/certs/b3_gentle_q8_execution_manifest_v1_20260823.json` | 9,028 | `8ebcd08cfb5c1bbf15c90410de19728d850b04e75a92009440ca24a12a506c71` |

checker はこの二つの path / bytes / SHA256 を hard-pin し、manifest 内 receipt pin、author-separation 契約、全 mirror digest も fail-closed で照合する。manifest に記載された producer path は opaque metadata としてのみ扱い、そのファイルを開いていない。

独立側の frozen public inputs は mail、定義・corpus notes、論文 PDF、Week-3 Q8 `1a.v2` / derived calibration、cross-checked K9/S4 certificates、および既照合の 972-row `M` roof である。論文の荷重箇所は PDF page image で確認した（2401: Def.3.1、(3.10)–(3.11)、Prop.3.6、Def.3.7、Prop.3.12 (3.60); 2405: marking (3.6)、Prop.3.6、Thm.4.3）。

## 2. marked quotient の独立導出

K9 certificate を `D_9^3` の paper marking から全探索し、

- `|G9|=2916`, `|G9'|=729`, `G9/G9' = C2^2`;
- K9 candidates 8,748 = pass 108 + h10-fail 7,776 + h11-fail 864;
- pass 108 は 2405 Thm.4.3 の閉形式と集合として一致

を得た。

Q8 は `x=i`, `y=j`, `z=(ij)^(-1)=-k` として独立に演算した。共有 abelian quotient の座標を

\[
q_{ab}=(\text{i coefficient},\text{j coefficient})=(e_2,e_1)\in C_2^2
\]

に固定すると、marked subgroup は direct product ではなく

\[
J_Q=G9\times_{C_2^2}Q8,
\qquad |J_Q|=\frac{2916\cdot8}{4}=5832
\]

である。全 5,832 座標を明示構成し、marked `x,y` がその全体を生成することを確認した。direct-product mutant の位数 23,328 は棄却される。

G9 と Q8 の共通 quotient の位数は `gcd(2916,8)=4` を割るので可換 2-group であり、G9 側では `G9'` を殺して `C2^2` を経由する。上の marked `C2^2` 相関を明示した 5,832 元生成計算により、非 direct な Goursat 相関を exact-pin した。

さらに `[x,y]` の marked normal closure を独立に構成し、

\[
J_Q'=G9'\times Q8',\qquad |J_Q'|=729\cdot2=1458
\]

を得た。`J_Q` は solvable、`PSL(2,8)` は位数 504 の nonabelian simple/perfect group なので非自明な共通 quotient を持たず、

\[
F_2/(K_Q)_{F_2}=J_Q\times PSL(2,8),\quad
|F_2/(K_Q)_{F_2}|=5832\cdot504=2,939,328.
\]

従って full derived order は `1458*504=734,832`、`K_ord=lcm(18,4,9)=36`。事前登録 raw universe と charming candidate count は

\[
36\cdot2,939,328=105,815,808,
\qquad 24\cdot734,832=17,635,968.
\]

## 3. full predicate と全 fibre

Week-3 Q8 の 8 候補を独立再生すると pass 4 / h11-fail 4。mod 36 source では各 charming `m` に central `f_Q` が一意で、48 候補は pass 24 / h11-fail 24、`m -> m+18` で符号が 24/24 すべて反転した。

`J_Q` derived 内の全 `24*1458=34,992` 候補を二 hexagon と onto まで再生した結果は次の通り。

| stage | count |
|---|---:|
| h10 fail | 31,104 |
| h11 fail | 3,672 |
| pass | 216 |

pass 216 行はすべて generated order 5,832。K9 108 行の各々に Q8 lift が厳密に 2 本あり、集合として完全一致した。

PSL 側は `certificates/S4.v2.json` の全 3,024 `generation_detail` records を GF(8) 行列で再計算し、pass 54 / h10-fail 2,640 / h11-fail 330 を得た。ordered 54-row calibration は membership filter ではなく、全 3,024 行から得た pass 集合との equality/hash calibration にだけ使った。

direct-product split roof により、216 の各 `J_Q` row は同じ `m mod 9` を持つ PSL row 9 本と対応する。従って source は `216*9=1,944` 行。target は K9 108 行の各々に PSL row 9 本で `108*9=972` 行。全 source row を早期停止・settled filter・charming post-filter なしに (3.60) で縮約した結果、

```text
source rows          1,944
evaluated reductions 1,944
target rows            972
fibre histogram      {2: 972}
empty fibres              0
```

producer の joint/source/target rosters は、producer 固有の row 順序や ID を数学的同一性と混同せず、(i) semantic set、(ii) ID↔row digest join、(iii) source↔joint join、(iv) source↔target direct (3.60) join、(v) target fibre の source-ID vector の全てを別々に exact-check した。producer canonical digests 10 本も再計算して一致した。

## 4. destructive controls と token routing

次をすべて fail-closed で実行した。

- source omission / duplicate、target key flip、reduction key flip;
- Q8 central-sign flip、paper-`m` shift;
- direct product in place of `C2^2` fibre product;
- charming unit / charming commutator の脱落;
- charming/onto/full-predicate の混同（onto だが hexagon fail の Q8 fixture が 4 行）;
- settled-only source filter;
- noncommuting word order reversal、sigma1/sigma2 decoder swap、word-as-inverse convention（各 3,024 行中 96 stage mismatches）;
- `m -> m+36` と `f_Q -> f_Q*x^4` の representative invariance;
- positive token と fixed-negative token の分離。

空 fibre を人工的に作る control は `B3_FAKE_FIXED_TARGET` にだけ route し、`B3_SURVIVES_IN_NAMED_K` および `B3_ALL_648_FAKE` と衝突しない。本実データは空 fibre なしなので正 token のみを出した。

なお frozen `M` verdict は legacy schema で top-level `verified` が無く、明示値は `replay.verified=false` にある。checker は「top-level があれば false」を要求した上で、`replay.verified=false` を常に必須にした。両方欠落または true は hard failure であり、Lean status を緩めていない。

## 5. 再現コマンドと成果物

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python crosscheck/check_b3_q8_source_census_v1.py --self-test-only
python crosscheck/check_b3_q8_source_census_v1.py `
  --receipt search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json `
  --manifest search/certs/b3_gentle_q8_execution_manifest_v1_20260823.json
```

full run は二回連続で同一 verdict hash を返した。

| artifact | bytes | SHA256 |
|---|---:|---|
| `crosscheck/check_b3_q8_source_census_v1.py` | 87,825 | `e1747a70f9cac0f1bc4a86d8571f3b272576c555d5000a857b43a3e2d0a6b1f5` |
| `crosscheck/verdicts/b3_q8_source_census_v1_20260823.json` | 12,535 | `724863b78a0a21554ff74a5ff85e404ddfa2b2752ab55f109d3df67ec1615914` |

verdict の `first_missing_datum` は `NONE_FOR_GATED_NAMED_K_Q_FULL_FIBRE`。これはこの有限 gate の欠品がないという意味だけで、全体定理を verified とするものではない。

本担当が変更したのは指定された checker、verdict、本返信の 3 ファイルだけ。git、workflow、producer、`sol/sol_reply_159_iv.md`、es7ops は変更・実行していない。
