# Luna reply 592 — grade-one decision-first probe v1

指定3ファイルだけを追加しました。producerは frozen v3 をimportし、その `PackedEchelon`、認証済みsealed-state reader/validator、集約写像を使用します。v4 bytewise reducer、LiteralExpander、ancestry/DAG、transition presentation、dual、degree-two、Task554 certificate は使用しません。

実装範囲:

- external state directory の prepare と4 exhausted blocksを認証し、2,014 old logical rows → block ranks `1509,1512,1512,1512` の lower-first route（logical cursor 8,059）を実装。
- lower/grade の2 live packed owners、lower grade companions、grade leads、target reduction coefficientsのみ保持。
- 256位置進捗と `LAST_LOGICAL_ROW_BEGIN/END`、`TARGET_REDUCTION_BEGIN/END`、`DECISION_SEAL_DONE` をflush出力。
- target直後に新stem/schemaの compact decision body と packed grade basis/remainderをatomic seal。terminalは `GRADE1_DECISION_MEMBER` または `GRADE1_DECISION_NONMEMBER`。
- wall/RSS capは `UNKNOWN_RESOURCE`、入力不備は `UNKNOWN_INPUT` とし、repository certificateは書かない。

serial検査:

```text
python -B -m py_compile search/d972_r07_a0_first_rung_grade1_decision_probe_v1.py search/check_d972_r07_a0_first_rung_grade1_decision_probe_v1.py
=> exit 0
python -B search/check_d972_r07_a0_first_rung_grade1_decision_probe_v1.py
=> {"fixture":"PASS","fixture_cursor":8,"forbidden_fields":"PASS","markers":"PASS","member":"PASS","mutation_rejections":5,"nonmember":"REFERENCE_PASS","registered_cursor":8059,"routing":"PASS","segments":4,"target_coefficients":"PASS","truncated_missing":"PASS"}
```

ファイルサイズ / SHA-256:

```text
9490  5F1A81B5614559BB1FABB85B57A23CD0AB0111719BE972059A5607EB49F07CEA  search/d972_r07_a0_first_rung_grade1_decision_probe_v1.py
3836  28FC6B60EB235C664227635B24C686A03FC22B69AB5845609F8851B73A1DD86E  search/check_d972_r07_a0_first_rung_grade1_decision_probe_v1.py
```

実8,059-row production calculationは指示どおりローカル実行していません。従って本返信は fixture-only evidence であり、production decision readinessは未確立です。

GRADE1_DECISION_PROBE_NOT_READY
