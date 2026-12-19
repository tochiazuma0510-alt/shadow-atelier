# Luna reply — D972 k=9 relative hunt v2

## Disposition

`v1` は変更せず、型を修理した `v2` を追加した。これは GHA 用 producer と GAP 非依存 checker の設計・実装であり、私はローカル GAP を実行していない。したがって本便から terminal A/B は出していない（`UNKNOWN`）。workflow、commit、dispatch も行っていない。

追加ファイル:

- `search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v2.g`
- `search/check_d972_b4_k9_relative_c3_v2.py`
- 本返信

Python の静的 selftest は通過した。

```text
D972_B4_K9_RELATIVE_C3_V2_SELFTEST_PASS
stable_B3=81 B4=9 active_B3=54 active_B4=6
order_canary=true negative_fixture=true
```

## v1 からの数学的修正

1. `H := <lx,ly>` を F₂ 像、`P := <lx,l13,ly>` を full PB₃ 像として別々に計算する。`charming_onto` は単なる H→M の全射ではなく

   ```text
   H = P  and  P -> M is onto.
   ```

   また below-M typed extension の必要条件に `|ker(H→M)| > 1` を置いた。`ker=1` は M の再標識であり、extension と数えない。`H_to_M_kernel_order`、`P_to_M_kernel_order`、`H_equals_P`、`P_to_M_onto` を各行に保存する。

2. PB₃ の正本 marking は pure-generator 順序 `[x12,x13,x23]`、中心は source の native word
   `c=x12*x13*x23=(s1*s2)^3` として再構成した。marked roof では
   `x12 -> X`、`x13 -> X^-1*Y^-1`、`x23 -> Y` を使う。

3. W-4 と `search/check_ls_d972_v3.py` の辞書に合わせ、

   ```text
   paper tau(y)=y^-1*x^-1
              = GAP X^-1*Y^-1
              = (Y*X)^-1.
   ```

   v1 の `(X*Y)^-1` は明示的に拒否する。checker には非可換 permutation fixture でこの順序を区別する canary と、paper `f*x^m` ↔ GAP `X^m*f` canary を入れた。

4. B4-stability を scalar character stability と同一視しない。B4-active 6 vectors について、4つの strand-deletion 像を束ねた

   ```text
   PB4 -> (M x C9)^4
   ```

   を実際に構成し、その map の kernel に対して四 deletion と五 A.18 coface を replay する。さらに `s1,s2,s3` による共役を両向きで kernel の Schreier generators に直接適用し、`combined_kernel_B4_stable` を別フラグで出す。scalar の通過だけでは `typed_extension` を立てない。

## 固定 972 行と outside-648

word-key artifact は SHA-256 と 972 行数を固定する。

```text
search/certs/d972_b4_word_key_artifact_v1_20260816.json
564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
```

さらに artifact 自身が持つ canonical target-key / tuple pins を再計算して固定する。これが frozen 972 rows と既存 canonical scan の結合点である。

```text
source_target_key_digest: 9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62
frozen_tuple_sha256:      32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91
canonical_bytes_sha256:   283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930
```

canonical 972-row cert もファイル SHA と row-list SHA を output にピン留めする。

```text
search/certs/ihnec_r4b_run_20260801.json
file: fdf5fd367cdd00e4aafde4d1ac4ef3708e6f3efd338f7b7945646879e0002fd2
rows: e9e1cb711dc700b3588902b7b05f83ae0ca1967983d70d46fc22825b96b0136c
```

ただしこの canonical cert と frozen word rows には `Im(Ih_M)` の typed arithmetic map も outside-648 の lossless label もない。従って v2 は `outside_648_identified=false`、`terminal_allowed=false` を固定する。有限探索で全行が失敗しても terminal A とは呼ばない。

checker は producer の GAP row bits を再計算しない。独立 Python 側に marked quotient がなく、再計算を装うと独立性を失うためである。代わりに bits の長さ、`fail_indices` の整合、source/canonical SHA、stable universe、順序 canary、負の fail-index fixture を検査する。

## GHA 実行指示

親が既存の Luna/GHA broker から実行する preamble は次の通り。repo root で、GAP は必ず wrapper 経由にする。

```powershell
$env:D972_B4_K9_RELATIVE_C3_V2_OUTPUT='ci/out/d972_b4_k9_relative_c3_v2.json'
.\gap.ps1 search/probe/b4_cal_v1/d972_b4_k9_relative_c3_v2.g
python search/check_d972_b4_k9_relative_c3_v2.py --receipt ci/out/d972_b4_k9_relative_c3_v2.json
```

producer 内の universe は B3=81、B4=9、center-active は B3=54、B4=6 を要求する。GHA 実行後は output の `typed_extension=true` 行だけが候補であり、`terminal_allowed=false` と `outside_648_identified=false` は bridge が別途解決されるまで維持する。

## 既知の制限

- 非 split H²、3 次元以上の F₃ module、global/cofinal lift は宇宙外。
- `combined_kernel_B4_stable` が GAP の fp kernel 共役検査で `fail`/未計算になった場合、B4 scalar stable だけを根拠に昇格しない。
- canonical 972 行との syntactic pin は lossless だが、それだけでは outside-648 の算術由来を同定しない。

従ってこの便の確定事項は「誤った v1 型を排し、B4 kernel/A.18 条件を含む preregistered C9 universe を GHA で測れる形にした」までであり、A/B の決着は GHA receipt 後も typed arithmetic/outside bridge が必要である。
