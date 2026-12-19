# KBMAG 1.6.0 wrapper v3: failure-preserving audit

## 判定

run `31964621602` の文脈では、公式 KBMAG 1.6.0 の build 自体は通った後、nested
GAP が非零終了した。v2 の外側でこの失敗を GAP `Error()` に変換すると、generic
[`gap-run.yml`](../.github/workflows/gap-run.yml) の `set -euo pipefail` と GAP/`tee`
pipeline が step を停止し、後段の `actions/upload-artifact` に到達しない。そのため
`ci/out` の nested log が収集されない。

この便では v2 を上書きせず、新規
[`search/d972_b4_norm_tietze_gap_driver_v3.g`](../search/d972_b4_norm_tietze_gap_driver_v3.g)
を作った。これは「失敗を成功に見せない」ための非終端・旧 rho route であり、B や
verified/terminal の主張ではない。

## v3 の failure-preserving 経路

* 公式 asset URL、SHA256、v1 source SHA、専用 `/tmp/d972_b4_kbmag160_v3` root を
  固定する。build 本体は subshell 内 `set -eu`、curl、sha256、tar、展開先/
  `PackageInfo.g` version=1.6.0、configure、make を順に実行する。
* build と nested GAP はそれぞれ status file と `ci/out` log に終了値を保存する。
  外側の `Exec` はその失敗を GAP exception にしない。したがって nested GAP 非零時も
  outer GAP は通常終了し、generic runner の artifact upload まで進む。
* nested 非零時は `NESTED_GAP_FAILED`、build 非零時は `BUILD_FAILED` として、log の
  最大 4000 文字 tail を stdout と wrapper receipt に出す。nested log 自体も
  `ci/out` に残る。receipt write が失敗しても failure marker は PASS にならない。
* nested exit=0 でも package marker、v1 final marker、`Error,`/`Syntax error:` 不在、
  v1 receipt schema/status/producer/checker exit code を全て検査する。どれかが欠ければ
  `NESTED_GATE_FAILED` または `V1_RECEIPT_GATE_FAILED` で停止する。
* `PASS` は上記全 gate 通過時だけ出る。wrapper receipt には
  `nonterminal=true`、`old_rho_used=false`、
  `global_b_status="UNKNOWN_NOT_GLOBAL_B"` を付け、failure/PASS の final marker には
  `nonterminal=true old_rho_used=false` を付ける。B4 terminal promotion は行わない。

従って run 31964621602 型の nested failure では、最終状態は明示的な非 PASS status と
diagnostic tail/log であり、upload を通すために失敗を握り潰す設計ではない。

## dispatch preamble（そのままの payload）

`<COMMIT_SHA>` はこの versioned file を含む commit に置換する。selftest の exact
dispatch は次の通り。

```text
gh workflow run gap-run.yml --ref <COMMIT_SHA> -f script=search/d972_b4_norm_tietze_gap_driver_v3.g -f preamble='D972_B4_KBMAG160_V3_SELFTEST:=1;;' -f out_dir=search/certs -f timeout_min=10 -f with_pquot_packages=false
```

production/diagnostic dispatch の exact preamble は次の通り（これは実行していない）。

```text
gh workflow run gap-run.yml --ref <COMMIT_SHA> -f script=search/d972_b4_norm_tietze_gap_driver_v3.g -f preamble='D972_B4_KBMAG160_V3_SELFTEST:=0;;' -f out_dir=search/certs -f timeout_min=330 -f with_pquot_packages=false
```

収集対象は `ci/out/` 配下の次のファイルである。

```text
ci/out/d972_b4_norm_tietze_gap_driver_v3.json
ci/out/d972_b4_norm_tietze_gap_driver_v3_build.log
ci/out/d972_b4_norm_tietze_gap_driver_v3_nested.log
ci/out/d972_b4_norm_tietze_gap_driver_v1.json   (生成済みなら)
ci/out/run.log
```

## selftest/static audit

`D972_B4_KBMAG160_V3_SELFTEST:=1` 分岐は `Exec`、`LoadPackage`、curl、tar、configure、
make、nested GAP を実行しない。固定 URL/version/SHA/path、`/tmp/gaproot` を含む nested
`-l` root list、package/version gate、status/log/tail/final-marker gate、v1 receipt gate
の文字検査と、実ファイル v1 source の SHA256 を Python で照合した。

```text
new_file=PASS
no_join_global=PASS
fixed_sha=PASS
v1_sha_matches=PASS
selftest_no_exec_branch=PASS
roots=PASS
build_set_eu=PASS
nested_status=PASS
bounded_tail=PASS
nonterminal=PASS
no_false_b=PASS
static_checks=PASS
```

この便では local GAP、network/download/build、workflow dispatch、git を実行していない。

## SHA256 / provenance

* `search/d972_b4_norm_tietze_gap_driver_v3.g` —
  `7cd72c19d266712890be463a1c8bee4c66ef5b7d54438804a24f522d463cb7b7`
* immutable `search/d972_b4_norm_tietze_gap_driver_v1.g` —
  `e2ac9216c21f06737d6d6bf5300889b8ae9b958c3829c0932539ea9a962c4398`
* official KBMAG 1.6.0 asset —
  `de28d1dcaabbca77561ab74a0a66588358938e58ad4dcadb1a8e479e36c7228a`

公式 asset URL:
<https://github.com/gap-packages/kbmag/releases/download/v1.6.0/kbmag-1.6.0.tar.gz>
