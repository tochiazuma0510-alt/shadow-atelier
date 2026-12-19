# 152-B4 A.18 finite-image D-tilde digest audit

対象は GHA run `31961726889`（head `5ac30fd238d0d2a3bd0b87b7b96ec64b4edb94df`、2026-08-16）と、
`search/d972_b4_a18_finite_image_v1.g` の `A18 finite D-tilde digest drift` です。

## 判定

これは入力数学データの漂移でも、GQuotients の順序依存でもありません。GAP producer の D-tilde 再計算が、
固定済み Python canonical computation と一致しないための決定的な producer-side mismatch です。失敗位置は
有限群 shelf の探索より前で、GAP 4.16.0 + packages の読み込み直後に `D972A18FLoad()` が停止しています。
従ってこの run は候補像・非存在・B 判定を何も生成していません。

## 根拠

- `gh run view 31961726889 --log-failed` の実行環境は `GAPInfo.Version=4.16.0`、`GAPInfo.RootPaths` は
  `/tmp/gaproot` 等で、入力後の唯一の診断は `Error, A18 finite D-tilde digest drift` です。
- run の対象 commit から API で取得した GAP/Python 2 ファイルは、作業ツリーの同名ファイルと byte-for-byte
  一致しました（`fc.exe /n` の差分なし）。したがって「GHA が古い script を読んだ」という説明は棄却します。
- GAP はこの行に到達しているので、source JSON SHA、word-artifact file SHA、raw-relator digest、raw A.18
  rows digest、158-row presentation digest、および 972 行の長さ gate はすべて通過しています。
- 独立 Python checker の再計算は次で PASS します。

  ```text
  python -m py_compile search/check_d972_b4_a18_finite_image_v1.py
  python search/check_d972_b4_a18_finite_image_v1.py --selftest
  D972_B4_A18_FINITE_IMAGE_V1_SELFTEST_PASS
  D972_B4_A18_FINITE_IMAGE_V1_FINAL_MARKER status=PASS
  ```

  同 checker は固定入力から 972 word を再構成し、`32cdc85b315817e939feca628bc15235a55664157ca1e272815a53f1de4631ef`
  を得ています。従って期待値自体は入力に対して不安定ではありません。

## コード監査

GAP 側は `row[3]` の F2 word を `1 -> 1`, `2 -> 4`（符号保存）に写し、5 つの marked substitution、各部分語の
free reduction、最後の free reduction を行います。Python 側の `exact_dtilde()` と式・置換順・generator word
（`x45=[-6,-5,-3]`, `x15=[-3,-2,-1]`）は一致しています。従ってこの静的監査だけでは GAP の実値を再現して
不一致箇所を特定できませんが、入力・定数・式の変更や digest の repin を正当化する証拠はありません。

## 修理方針

今回は scoped script を変更していません。`DtildeSha` を現在の GAP 出力へ repin すること、digest gate を外す
こと、または GAP producer を Python producer に置換することは、独立性または fail-closed 契約を壊すため不許可です。
`SignInt`・`row[3]` の型・各中間語を GAP 側で出力する専用診断を別版として作り、Python の row-by-row fixture と
照合してから修理すべきです。その診断または修正版を GHA で再実行するまでは、この lane は `UNKNOWN/STOP`
（digest contract failure）として扱います。

なお run `31961162328` は同じ script の別試行ですが `Error, A18 finite: JSON package unavailable` で停止しており、
D-tilde mismatch の反証にも修理確認にもなりません。

## 変更・検証範囲

追加した versioned diagnostic は次の 3 ファイルです。

- `search/d972_b4_a18_finite_digest_diag_v1.g`
- `search/check_d972_b4_a18_finite_digest_diag_v1.py`
- `search/certs/d972_b4_a18_finite_dtilde_rows_fixture_v1_20260817.json`

Python helper は production checker を import せず、固定 input と word artifact から 972 行を再生成して、各行の
canonical word と SHA-256 を fixture に凍結します。fixture は 1,142,103 bytes（上限 2,000,000 bytes）です。
GAP diagnostic は fixture file SHA、source/word SHA、各 fixture row の digest/count を検査してから、各行を GAP 側で
再構成します。最初の不一致では row/key、source F2、mapped word、5 component の raw/reduced、actual/expected
serialization、row/global digest、`TypeObj`/`SignInt` を出して fail-closed します。production GAP gate は変更していません。

再現コマンド（GAP は未実行）:

```text
python -m py_compile search/check_d972_b4_a18_finite_digest_diag_v1.py
python search/check_d972_b4_a18_finite_digest_diag_v1.py --selftest
python search/check_d972_b4_a18_finite_digest_diag_v1.py
```

Python の結果は `D972_B4_A18_FINITE_DIGEST_DIAG_PY_SELFTEST_PASS` と、row_count=972、
`dtilde_sha256=32cdc85b315817e939feca628bc15235a55664157ca1e272815a53f1de4631ef` です。
GHA での GAP 実行コマンドは次の通りです（dispatch はしていません）。

```text
gh workflow run gap-run.yml --ref <diagnostic-commit> -f script=search/d972_b4_a18_finite_digest_diag_v1.g -f out_dir=ci/out -f timeout_min=10 -f with_pquot_packages=true
```

固定値:

```text
source_sha256   c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9
words_sha256    564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9
dtilde_sha256   32cdc85b315817e939feca628bc15235a55664157ca1e272815a53f1de4631ef
fixture_sha256  aab097b31c2e4a85aab28c6ebb5f3853d7b5b99ef4eb8b331a1faf6626d4bfa6
gap_sha256      56a98e7d13c4b2278bd120e32af5286b95b79f140661e35a670d7276df24895f
python_sha256   da4a2663e9217d86b350ebadfe0abe4355a108f6fbba88c21679b3513868084d
```

## GHA diagnostic follow-up: exact root cause and v2 repair

GHA diagnostic run `31962716634` は row compare 前に `frozen fixture row contract drift at row 1` で停止しました。
row 1 の expected word は正しく `[]` で、expected row SHA も JSON `[]` の SHA でした。原因は GAP の型述語です。
GAP 4.16.0 では `IsString([])=true` なので、v1 の generic `D972A18FJson` は `IsString` 分岐を `IsList` 分岐より先に
評価し、空 signed-word を `""` と serialize します。これは fixture row-1 gate と、元の global D-tilde digest drift の
両方を同じく説明します。入力・数式・word order の漂移ではありません。

production v1 を上書きせず、次の versioned adapter を追加しました。

- `search/d972_b4_a18_finite_image_v2.g`

v2 は v1 の SHA-256 `f76571a14580bf27639677d7fa171e8e8f852f636cbf4c841ff2cbfde548af08` を固定し、norms digest の
needle が byte source に一度だけ存在することを確認します。その後 `ci/out/d972_b4_a18_finite_image_v2_patched.g` に
v1 の byte-faithful copy を作り、norms digest 呼び出しだけを `D972A18FV2WordRowsJson(norms)` に置換して `Read` します。
専用 serializer は signed integer list を直接 canonicalize し、空/非空 selftest と既知 fixture
`[[],[-1,2]]` の SHA `35de003eb84224aa2e5318dcd8ff125d9833ac5850b48b4367b224d82b1eb5eb` を fail-closed で確認します。

v2 GHA 実行コマンド（未 dispatch）:

```text
gh workflow run gap-run.yml --ref <repair-commit> -f script=search/d972_b4_a18_finite_image_v2.g -f out_dir=ci/out -f timeout_min=30 -f with_pquot_packages=true
```

修正版 adapter SHA:

```text
search/d972_b4_a18_finite_image_v2.g
1ea36253809142ffd42e11ff7159910f044587b78a635e024cdc6cbd8905f1bb
```

GAP はローカル実行していません。workflow YAML の変更、commit/push/dispatch、digest gate の緩和は行っていません。
