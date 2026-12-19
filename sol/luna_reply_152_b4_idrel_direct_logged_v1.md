# Luna reply 152 — B4 direct logged IdRel lane v1

## 実装結果

凍結済み `U=<u1,...,u6 | 158 relators>` をそのまま `FreeGroup(6)/158` として
`MonoidPresentationFpGroup` に渡し、IdRel の明示的な段階列を追加した。
禁止されている無制限の completion attribute は呼ばない。初期段階は
`InitialLoggedRulesOfPresentation`、各段階は
`LoggedOnePassKB` → `LoggedRewriteReduce`、各 486 unique norm は
`LoggedReduceWordKB` で処理する。

各 stage artifact の row は

```text
[unique_index, original, reduced, log]
log = [[signed_original_relator_index, signed_conjugator], ...]
```

であり、GAP 側でも F6 free-group 等式
`product(rel_i^conjugator) * reduced = original` をチェックしてから書く。
972 行は 486 unique 行と凍結 duplicate map (972 entries) で完全に復元する。
非自明な bounded reduced word は A ではなく UNKNOWN とする。

## 新規ファイル

- `search/d972_b4_u_idrel_direct_logged_v1.g`
  - canonical input/word-artifact SHA、relator/norm digest、6/158/972/486 gates。
  - stage 0 と bounded pass 1 (または指定 `max_passes`) を stage ごとに書く。
  - rule/log/reduced-length、共役語長、各 row の総 log 文字数、内部 wall cap を fail-closed で記録。
  - IdRel 2.49 type-1 の不変量を警戒し、Initial/OnePass/RewriteReduce 後の全 rule triple を
    F6 で `lhs = Π(rel_i^conj) * rhs` replay する。無効 rule は使用せず除外し、件数・digest を
    `filter_audit` に記録する（stage 0 と各 bounded pass 前後）。
  - 全 486 unique rows が identity の stage のみ
    `B4_B_DIRECT_LOGGED_TERMINAL`。
- `search/check_d972_b4_u_idrel_direct_logged_v1.py`
  - GAP helper を共有しない独立 F6 checker。
  - frozen input、rho norm、486 unique、972 duplicate map を再計算。
  - 各 log を整数自由群で直接展開し、改竄 conjugator/relator/reduced を拒否。
  - `--selftest` は valid conjugated-relator toy と mutation rejection の 2 checks。
  - exit 0 = terminal、exit 2 = well-formed UNKNOWN、exit 1 = reject。
- `search/d972_b4_u_idrel_direct_logged_producer_v1.py`
  - GHA 外部 process timeout と GAP prelude (caps/output/input) wrapper。
  - Linux command は `gap -q --quitonbreak -o 2g`。
  - terminal return 0 は GAP returncode=0、checker returncode=0、terminal status の全条件。
- `search/d972_b4_u_idrel_direct_logged_toy_v1.g`
  - IdRel API の tiny `<a | a^2>` smoke source（B4 結論には不使用）。

## 静的/light 検査

実行済み（重い GAP はローカル禁止のため未実行）：

```text
STATIC_PREFLIGHT_PASS relators=158 unique=486 exact=972
TOY_F6_SELFTEST_PASS checks=2
TOY_IDREL_DIRECT_LOGGED_TOY_PASS rules=5 log_length=1 reduced=id
PARTIAL_RECEIPT_SMOKE_PASS unknown+mutation-reject
python -m py_compile ...  (pass)
```

固定入力を Python 独立 loader で読み、relator=158、unique=486、exact=972、norm SHA を確認した。
実際の IdRel pass 0/1 は GHA でのみ実行する。

## GHA 起動例 / preamble

親セッションから workflow の shell step または generic gap-run に次を渡す。

```text
python search/d972_b4_u_idrel_direct_logged_producer_v1.py \
  --output ci/out/d972_b4_u_idrel_direct_logged_v1.json \
  --max-passes 1 --max-rules 20000 --max-log-length 8192 \
  --max-conjugator-length 16384 --max-log-letters 200000 --max-reduced-length 4096 --max-wall-seconds 1800
```

wrapper が生成する GAP prelude は次の globals を束縛して source を `Read` する。
`D972_B4_IDREL_INPUT`, `D972_B4_IDREL_WORDS`, `D972_B4_IDREL_OUTPUT`,
`D972_B4_IDREL_MAX_PASSES`, `D972_B4_IDREL_MAX_RULES`,
`D972_B4_IDREL_MAX_LOG_LENGTH`, `D972_B4_IDREL_MAX_CONJUGATOR_LENGTH`,
`D972_B4_IDREL_MAX_LOG_LETTERS`, `D972_B4_IDREL_MAX_REDUCED_LENGTH`,
`D972_B4_IDREL_MAX_WALL_MS`。

出力に加えて `*.stage0.json`, `*.stage1.json` を artifact upload すること。
checker は receipt の artifact path が GHA で flat 化された場合も basename sibling を試す。

## SHA-256 (実装ファイル)

以下は今回の静的検査後の作業木 SHA（親が commit 後に再取得すること）。

```text
search/d972_b4_u_idrel_direct_logged_v1.g
  d618521f9060f4cb7b5a105162b4d775e665d96258fc835337967f4cc55afbe3
search/check_d972_b4_u_idrel_direct_logged_v1.py
  4d733a3fcb9a1e13f490383f57b648231ca547f2e8f2dd5b6b23934570448f93
search/d972_b4_u_idrel_direct_logged_producer_v1.py
  0603d337fe819d87964ab924e16bed568b1427ceb843b27a93f89e7a6e314303
search/d972_b4_u_idrel_direct_logged_toy_v1.g
  715f54f9ae820af8410eee646f1d13a102c6247c249ef7ded9acd43150d1c474
```

GHA run id / commit SHA は親の commit・dispatch 後に追記する。

## 判定含意

- `B4_B_DIRECT_LOGGED_TERMINAL` + checker pass は、凍結された U の 158 relators
  による全 972 exact norm の free-group logged identity certificate であり、
  この B4 lane の B 側（pentagon norm triviality）を直接証明する。
- `UNKNOWN_*`、rule/log/wall cap、partial stage、または checker reject は terminal でない。
- bounded stage の reduced nonidentity は U での非自明性を意味しないため、A witness と報告しない。
