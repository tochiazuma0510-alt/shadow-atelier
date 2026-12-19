# KBMAG 1.6.0 wrapper v4 correction

## 修理判定

`search/d972_b4_norm_tietze_gap_driver_v3.g` は既存 tracked の canonical
100-step/61-generator norm-Tietze driver だった。v3 の内容を KBMAG wrapper として
上書きしていたため、HEAD 内容へ復元した。復元後の v3 SHA256 は
`718f303e2370799b0cc5fb796e6fec2ae9b67281789df339e52c41ba79e31683` である。

failure-preserving KBMAG wrapper は新規
[`search/d972_b4_norm_tietze_gap_driver_v4.g`](../search/d972_b4_norm_tietze_gap_driver_v4.g)
へ分離した。v4 は run `31964621602` 型の nested GAP 非零終了時に GAP `Error()` を
投げず、build/nested status、log、最大4000文字の diagnostic tail、明示的 failure
receipt を `ci/out` に残す。generic `gap-run` の artifact upload へ到達するが、`PASS`
は全 gate 通過時だけである。

`GetEnv` は使用しない。nested `-l` roots は固定 `/home/runner/gap`、`/tmp/gaproot`、
専用 `/tmp/d972_b4_kbmag160_v4` とし、固定 root も shell metacharacter 検査後に quote
する。公式 asset/version/SHA、source SHA、package marker、v1 receipt、nested error
marker の gate を保持する。

## route scope

これは raw A.18 route ではない。receipt と marker に次を必ず記録する。

```text
raw_a18_used=false
route_scope=LOCAL_NONTERMINAL_CURRENT_RHO_158
```

`old_rho_used` は出力せず、canonical raw A18、B、verified、terminal の主張もしない。
成功 status も `KBMAG_CANDIDATE_PENDING_REPLAY` を包む非終端 local 158 lane である。

## exact dispatch preamble

`<COMMIT_SHA>` は v4 と依存 source を含む commit に置換する。selftest は次の exact
payload である。

```text
gh workflow run gap-run.yml --ref <COMMIT_SHA> -f script=search/d972_b4_norm_tietze_gap_driver_v4.g -f preamble='D972_B4_KBMAG160_V4_SELFTEST:=1;;' -f out_dir=search/certs -f timeout_min=10 -f with_pquot_packages=false
```

production/diagnostic dispatch は次の exact payload である（未実行）。

```text
gh workflow run gap-run.yml --ref <COMMIT_SHA> -f script=search/d972_b4_norm_tietze_gap_driver_v4.g -f preamble='D972_B4_KBMAG160_V4_SELFTEST:=0;;' -f out_dir=search/certs -f timeout_min=330 -f with_pquot_packages=false
```

収集対象は次である。

```text
ci/out/d972_b4_norm_tietze_gap_driver_v4.json
ci/out/d972_b4_norm_tietze_gap_driver_v4_build.log
ci/out/d972_b4_norm_tietze_gap_driver_v4_nested.log
ci/out/d972_b4_norm_tietze_gap_driver_v1.json   (生成済みなら)
ci/out/run.log
```

## static checks

Python のみで次を確認した。

```text
exists=PASS
v3_hash=PASS
official_sha=PASS
source_sha=PASS
fixed_root=PASS
route=PASS
nested_status=PASS
tail=PASS
build_gate=PASS
selftest_exec_split=PASS
```

v4 selftest 分岐は `Exec`、`LoadPackage`、curl、tar、configure、make、nested GAP を
実行しない。この便では local GAP、git、workflow dispatch は実行していない。

## SHA256 / provenance

* restored tracked `search/d972_b4_norm_tietze_gap_driver_v3.g` —
  `718f303e2370799b0cc5fb796e6fec2ae9b67281789df339e52c41ba79e31683`
* new `search/d972_b4_norm_tietze_gap_driver_v4.g` —
  `39fa5441cc9bf2dfbf96ae698553e427500a57c26f6d03f9c897e8fac6525e50`
* immutable v1 source —
  `e2ac9216c21f06737d6d6bf5300889b8ae9b958c3829c0932539ea9a962c4398`
* official KBMAG 1.6.0 asset —
  `de28d1dcaabbca77561ab74a0a66588358938e58ad4dcadb1a8e479e36c7228a`

公式 asset URL:
<https://github.com/gap-packages/kbmag/releases/download/v1.6.0/kbmag-1.6.0.tar.gz>

