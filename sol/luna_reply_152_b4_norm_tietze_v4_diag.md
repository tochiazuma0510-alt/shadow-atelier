# Luna reply 152 — run 31953364705 norm/Tietze diagnostic

Date: 2026-08-16

## Result

The GHA failure was a synchronized one-character SHA pin typo, not a producer or Tietze replay failure.

Run metadata:

- run: 31953364705
- head: 7df6e7bd4d950bf78cbb476c37fd88035de8450c
- workflow: gap-run
- GAP/package bootstrap and package-load stages passed
- producer exited at the frozen digest gate; artifact upload was consequently skipped

The frozen v2 producer emits the 64-hex digest

    2327388540e9095b2c7ca9b6d0d1f9de2295e3400b0430bdf97b672d02ce7451

but the v4 producer had pinned its 63-hex prefix ending in ...ce745. Therefore the v4 wrapper raised:

    ValueError: 100-step final relator digest drift

The same stale prefix was present in the synchronized checker, KBMAG consumer, and GAP driver gates.

## Applied diff

Exactly one trailing character was added to the final-relator SHA in each file:

- search/d972_b4_norm_tietze_trace_v4.py:27
- crosscheck/check_d972_b4_norm_tietze_dense_v3.py:30
- search/d972_b4_norm_tietze_kbmag_consumer_v4.g:58
- search/d972_b4_norm_tietze_gap_driver_v3.g:200

No algorithm, input, source pin, workflow, or terminal-status logic changed.

Post-fix SHA-256:

    1949d8bbd5533c89252b447b8ed9500feaa18d07147db6030604ec85d05f0e91  search/d972_b4_norm_tietze_trace_v4.py
    012ca39e3987fcdca7e8d3f57ca0173fea188ae49ff708c09a93c34bb2433a7a  crosscheck/check_d972_b4_norm_tietze_dense_v3.py
    abbaaab10f6e01eb052e2b94f7da11e5b2dda34fae4e9e0cee7b7c7c8a08f921  search/d972_b4_norm_tietze_kbmag_consumer_v4.g
    2278e025a98e4ef0fe4f66ca7a41097d27f80964a28937716ced7781d0e4ff2b  search/d972_b4_norm_tietze_gap_driver_v3.g

## Python-only verification

All outputs were written under the Windows temporary directory; no local GAP was run.

- v4 producer selftest: PASS
- v3 independent checker selftest: PASS
- exact 100-step v4 producer: exit 0
  - schema: d972-b4-norm-tietze-trace/v4
  - steps: 100
  - final generators: 61
  - final norm empty count: 2/972
  - status: UNKNOWN_STAGE_LIMIT
  - final relator SHA: ...ce7451
  - final norm SHA: 325aecb390f4c8107a92be3cca8ed16f396f1baec49b973488f8822b43bf4d70
- exact v3 checker: exit 0
  - schema: d972-b4-norm-tietze-dense-check/v3
  - independent_tietze_replay: true
  - status: UNKNOWN_STAGE_LIMIT

This fixes the launch blocker only. The lane remains a nonterminal UNKNOWN candidate because only 100 Tietze steps ran and 2 of 972 norms were empty.

