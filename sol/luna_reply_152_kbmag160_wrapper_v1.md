# KBMAG 1.6.0 official wrapper audit

## 実装結果

新規 `search/d972_b4_norm_tietze_gap_driver_v2.g` を追加した。既存の
`search/d972_b4_norm_tietze_gap_driver_v1.g` は変更していない。generic `gap-run` から
v2 を読むと、outer GAP が次を順に行う。

1. 公式 release asset
   `https://github.com/gap-packages/kbmag/releases/download/v1.6.0/kbmag-1.6.0.tar.gz`
   を専用 `/tmp/d972_b4_kbmag160` に `curl --fail --location --retry 3` で取得する。
2. 固定 SHA256
   `de28d1dcaabbca77561ab74a0a66588358938e58ad4dcadb1a8e479e36c7228a` を
   `sha256sum --check --status` で検査する。
3. `/tmp/d972_b4_kbmag160/pkg/kbmag` に展開し、`PackageInfo.g` の
   `Version := "1.6.0"`、`./configure <GAPROOT>`、`make -j2` を検査する。
4. `GAPInfo.RootPaths`（GAPROOT を補完）、`/tmp/gaproot`、専用 root をまとめた
   `-l` 引数で nested GAP を起動する。nested driver は `PackageInfo("kbmag")`
   の version=1.6.0 を再確認した後、
   `D972_B4_NORM_TZ_BOOTSTRAP:=0` を束縛して不変の v1 driver を `Read` する。
5. nested の exit-status file、log、PackageInfo marker、v1 の
   `d972-b4-norm-tietze-gap-driver/v1` receipt、`KBMAG_CANDIDATE_PENDING_REPLAY`、
   `B4_NORM_TZ_GAP_DRIVER_FINAL_MARKER` を全て fail-closed で検査し、通過時だけ
   wrapper receipt と `D972_B4_KBMAG160_WRAPPER_FINAL_MARKER status=PASS` を出す。

各 shell path は固定値または `GAPROOT`/`GAPInfo.RootPaths` を文字検査してから single-quote
する。configure/make と nested GAP の両方について、コマンド終了値を専用 status file に
記録し、外側の `Exec` の戻り値だけには依存しない。失敗時には wrapper receipt/最終 marker
を出さない。

## selftest と検査結果

`D972_B4_NORM_TZ160_SELFTEST:=1` 分岐は `Exec`、`LoadPackage`、curl、tar、nested GAP を
実行しない。固定 URL、version、SHA、専用 root、archive path、v1 source path を照合し、
さらに現在の v1 source の SHA256 を再計算してから selftest marker を出す。

GAP は起動せず、Python の静的検査で以下を確認した。

* 固定 URL/SHA/path/source-SHA が存在。
* `/tmp/gaproot` と outer の main roots が nested `-l` root list に入る。
* nested の `PackageInfo("kbmag")` version gate が 1.6.0。
* `BOOTSTRAP:=0`、v1 `Read`、v1 receipt schema/status、log/error/status/final-marker gate が存在。
* v1 source SHA は実ファイルと一致。

実行結果：

```text
v1_sha256 = e2ac9216c21f06737d6d6bf5300889b8ae9b958c3829c0932539ea9a962c4398
v2_sha256 = d25de38cce6495454c1e665806170f6e13630a33fed3fb1922f2e22545bbdb6d
static_checks = PASS
```

実際の GHA download/build/nested GAP はこの作業では実行していない（従って release
asset の取得成功や KBMAG の実行成功を主張しない）。

## 制限

これは公式 KBMAG 1.6.0 を確実に選択する wrapper であり、KBMAG の rewrite 結果や v1
の candidate status を B/verified に昇格させるものではない。最終 v1 receipt 自体が
`KBMAG_CANDIDATE_PENDING_REPLAY` である限り、wrapper の成功は「公式 package build と
v1 lane の fail-closed replay が完了した」ことだけを証明する。

## 追補：親修正版の敵対的再監査

親修正版では build body が明示的に

```sh
rm -f status; ( set -eu; curl; sha256sum --check; tar; configure; make ) > log 2>&1
rc=$?; printf '%s' "$rc" > status; exit "$rc"
```

となっている。従って curl/SHA/tar/configure/make のいずれかが失敗すれば subshell は
直ちに終了し、外側の `rc` と status file に非零値が記録される。SHA 検査失敗を後続の
tar が覆す、という従来の fail-open は残っていない。`src=$(find ...)`、`test`、展開先の
移動、`PackageInfo.g` の存在/version 検査も `set -e` の下にある。

Root 構成は outer `GAPInfo.RootPaths`（空なら GAPROOT を補完）、`/tmp/gaproot`、専用
`/tmp/d972_b4_kbmag160` の順で、nested command の一つの single-quoted `-l` 引数に渡る。
各 root は shell metacharacter 検査済みである。nested 側は `PackageInfo("kbmag")` の
version=1.6.0 を検査してから v1 を読むため、古い system KBMAG が選ばれた場合は非零終了
して fail-closed になる。

残る provenance 上の注意は、専用 root が `-l` list の最後なので、同じ version=1.6.0 の
別 KBMAG が main root に存在する場合まで、loaded package の installation path を専用 root
へ束縛してはいない点である。通常の setup-gap では version gate で十分だが、公式 asset
そのものの選択を完全に主張する receipt には、`PackageInfo`/library path が専用 root を
指す追加ゲートが望ましい。これは旧 version を通す fail-open ではないが、provenance の
残余 UNKNOWN である。

receipt/marker/error gate は、nested exit status=0、package-version marker、v1 final marker、
`Error,`/`Syntax error:` 不在、v1 receipt schema/status/producer/checker exit=0 を全て要求
しており、論理的な promotion は fail-closed である。一方、run 前に `ci/out` の v1/wrapper
receipt と nested log を削除していないため、失敗 run 後に stale artifact が残る可能性は
ある。ただし current log の marker と nested status、current v1 receipt の書込みが同時に
揃わない限り wrapper final marker は出ない。これは収集物の衛生上の注意であり、PASS
promotion を単独で開く欠陥ではない。

generic `gap-run` compatibility は、v2/v1 とも `QUIT` を持たず Read context で終了し、
相対 repository path を generic runner の checkout root から読むため PASS。selftest 分岐は
依然として `Exec`/package load/network/nested GAP を実行しない。今回の再監査では GAP、
network、workflow、git を実行していない。

## SHA256

* `search/d972_b4_norm_tietze_gap_driver_v2.g`（親修正版） — `d25de38cce6495454c1e665806170f6e13630a33fed3fb1922f2e22545bbdb6d`
* immutable `search/d972_b4_norm_tietze_gap_driver_v1.g` — `e2ac9216c21f06737d6d6bf5300889b8ae9b958c3829c0932539ea9a962c4398`
* official KBMAG 1.6.0 asset — `de28d1dcaabbca77561ab74a0a66588358938e58ad4dcadb1a8e479e36c7228a`

参照：公式 release asset URL（上記）、公式修正の追跡先として依頼文指定の
`gap-packages/kbmag` issue #34 / PR #40。
