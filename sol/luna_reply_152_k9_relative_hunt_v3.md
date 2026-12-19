# Luna reply — D972 k=9 relative hunt v3

## 判定

`v2` は変更せず、意味論修正版 `v3` を追加した。ローカル GAP は実行していない。今回の成果は GHA 用 producer/checker と cohomology lane の実装であり、A/B の terminal 判定ではない。`outside_648` の typed label と arithmetic bridge が未接続なので、有限 lane の出力だけでは terminal A を許可しない。

## v3 の修正点

- PB3 の canonical marking は `[x12,x13,x23]` に固定し、A.18 の paper triples `[x12,x23,x13]` 等を全て `[1,3,2]` で canonicalize した。`cofaceCanonicalPass` は五つの canonical literal word を実際に比較する。
- paper/native の中心は `c=x12*x13*x23=(s1*s2)^3`、marked roof は
  `x12 -> X`, `x13 -> X^-1*Y^-1`, `x23 -> Y`。`tau` は GAP の `X^-1*Y^-1=(Y*X)^-1` であり、v1 の `(X*Y)^-1` は canary で拒否する。
- B4 の C9 部分は「各 deletion が独立に C9 を評価する」意味ではなく、明示的に
  `N=ker((p_i mod M)_{i=1..4}, chi_z)`、標的 `M^4 x C9`、単一 global PB4 character とした。これは `(M x C9)^4` の diagonal-C9 subtarget であり、`global_character_diagonal_canary` と五 coface の deletion-word evaluation を receipt に出す。
- `N_PB3=∩_{i=1}^5 phi_i^{-1}(N)` を五 coface map の kernel intersection として計算し、joint map の kernel と exact equality を要求する。さらに候補 PB3 image `P=<lx,l13,ly>` の kernel、induced roof `P->M` の onto と kernel inclusion を同じ receipt で要求する。
- lower deletion は正本の向き
  `p4 o c_(sigma3^-1)=p3`, `p3 o c_(sigma2^-1)=p2`, `p2 o c_(sigma1^-1)=p1`
  を six marked PB4 generators 全てで検査する。
- B4 stability は scalar character stability では昇格せず、`ker(PB4 -> M^4 x C9)` の generators に対して `s1,s2,s3` の両 conjugation orientations を直接検査する。
- `ker(H->M)>1`, `H=P`, `P->M` onto を mandatory typed gate とした。`ker=1` は below-M extension ではなく M の再標識なので reject する。

## 追加したファイル

- `search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v3.g`
- `search/check_d972_b4_k9_relative_c3_v3.py`
- `search/probe/b4_cal_v1/d972_b4_k9_relative_c3_cohomology_v1.g`
- `search/check_d972_b4_k9_relative_c3_cohomology_v1.py`

Python 側は以下を通過した。

```text
D972_B4_K9_RELATIVE_C3_COHOMOLOGY_V1_SELFTEST_PASS
D972_B4_K9_RELATIVE_C3_V3_SELFTEST_PASS
stable_B3=81 B4=9 active_B3=54 active_B4=6
order_canary=true negative_fixture=true
```

GAP producer は未実行なので、上記は Python/static selftest のみである。独立 checker は producer の GAP row bits を再計算しない（marked finite quotient の helper を共有しないため）という v3 の制限を明記し、bits の長さ・fail-index 整合・canonical pins・coface/character gate を receipt 上で確認する。

## k=3 exact-cohomology lane の扱い

raw `C3^158` enumeration は採用しない。cohomology producer はまず exact `Q=B3/M` を `D972BuildBase(false)` で構成し、`AbelianInvariants(Q)` から `Hom(Q,Aut(C3)=C2)` の全数を計算する。二作用（trivial/parity）でなければ fail-closed する。

H² は 8.8M 元の Q を polycyclic API に直接渡さない。`Q0=G9 x PSL2(8)` の各因子について cohomolo の H¹/H² を測り、両因子の低次 cohomology 消滅が実測で成立した場合だけ、LHS で小さい `S3=Q/Q0` へ還元して trivial/parity の H¹/H² を出す。従って以下はまだ STOP のままである。

- cocycle representatives / extension-class representatives: `STOP_NOT_ENUMERATED`
- marked lift orbits and exact embedding gate: `STOP_NOT_ENUMERATED`
- factor H¹/H² の GHA receipt: 未実行

これは「H¹/H² 次元が出た」ことを extension classes と marked lifts の完全列挙へ誤昇格しないための停止である。cohomology lane 単独にも terminal A/B の権限はない。

## GHA 実行 preamble

Producer（既存 broker の GAP-only job）:

```powershell
$env:D972_B4_K9_RELATIVE_C3_V3_OUTPUT='ci/out/d972_b4_k9_relative_c3_v3.json'
.\gap.ps1 search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v3.g
python search/check_d972_b4_k9_relative_c3_v3.py --receipt ci/out/d972_b4_k9_relative_c3_v3.json
```

Cohomology lane（別 job。任意の HAP cross-check は最後の環境変数を `1` にする）:

```powershell
$env:D972_K9_COHOMOLOGY_OUTPUT='ci/out/d972_b4_k9_relative_c3_cohomology_v1.json'
$env:D972_K9_COHOMOLOGY_HAP='0'
.\gap.ps1 search/probe/b4_cal_v1/d972_b4_k9_relative_c3_cohomology_v1.g
python search/check_d972_b4_k9_relative_c3_cohomology_v1.py --receipt ci/out/d972_b4_k9_relative_c3_cohomology_v1.json
```

`HAP=1` は Q 全体を pc 化する指定ではなく、小さい S3 quotient の cross-check だけに使う。workflow YAML の変更、commit、dispatch は行っていない。

## 固定 bridge の限界

frozen 972 rows と canonical cert の pins は保持するが、現存 cert には typed `Im(Ih_M)` arithmetic map と outside-648 lossless label が無い。従って GHA が全 active vectors を有限に処理しても、結果カテゴリは candidate/UNKNOWN に留まり、A/B の terminal receipt にはならない。

SHA-256（今回追加物）:

```text
26788F98765000D7CEDD78396881ECDBC8130F19C506D47EBFDAE654E06D5AE4  search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v3.g
0E9C0D5C2044B1B4D65AF336F21E030270F7EE29C5C9D5DAFEF1F846787412C8  search/check_d972_b4_k9_relative_c3_v3.py
41808A549950446CA6DB0CEDAE25F9DCD47A2F890BB64DEF1FBF95B543DB0DB3  search/probe/b4_cal_v1/d972_b4_k9_relative_c3_cohomology_v1.g
FC4D7288459B34A62925DA53582CDB1C34E67A9EAA34F9A7828582A8666A3DC9  search/check_d972_b4_k9_relative_c3_cohomology_v1.py
```
