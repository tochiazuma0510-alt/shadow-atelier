# Luna reply 545 — bounded PSL504 payload canonical/checker repair

The pinned v2 certificate was consumed without rerunning Task538/closure. The
v3 producer free-reduces each conjugator, combines equal `(seed,word)` keys in
F3, removes zeroes, and sorts the result. Raw input is 553 terms with digest
`1b21f56f2309793719a9b004df1b1a7b157bac413ede22edb5adc39b6b2ba142`; the
derived canonical result is 388 terms with digest
`a795b9e00c464af4339835d456439a483a4c908bb9411be0829d92a9f8696148`.

Commands were run serially:

```text
python -u search/d972_r07_a0_psl504_member_payload_lift_v3.py
python -u search/check_d972_r07_a0_psl504_member_payload_lift_v3.py
```

The producer completed in approximately 55.6 s. The independent checker
completed in approximately 39.3 s after the final correction. Both exited 0.
The pinned inputs are v2 certificate 9,701 bytes,
`29efa11882ba76798ab0e9ca39c86476429d7066c4b203200e40d182af0c15f2`, and
`scratchpad/a0_v2_words.json` 106,133 bytes,
`fb191e30d269b5392acbebfce914905eeb0d10ed4292eac31bbbcb928ae62612`.

Results:

```text
terminal                         PSL504_FLOOR_MEMBER
compact seeds, Q0 identities     264 / 264 (44 x 6)
canonical literal Q0 identities  2328 / 2328 (388 x 6)
normalized exponent              (0,0), exact /18 divisibility per term
PSL504 six-occurrence replay     PASS
PB3 original two-row Fox gate    PASS
PB3 equivariance                 every left translate is zero
Q0 residual                      MATERIALISED_PROBLEM
Q0 residual support              82965
Q0 coefficient distribution      1:40794, 2:42171
Q0 residual SHA-256              922995928c0616177a0c6dff45b1b7366b07258c4f202409e3e97f5080cd60fa
literal projection support       0
```

The PB3 gate differentiates both literal `PB3_original_relations` with the
three-generator Fox gradient at `(a,b,c)`, then applies
`(v_b-v_a*a, v_c-v_a*a*b, aug(v_a))`; it does not merely check `abc=1`. The
checker independently rebuilds the marked PSL504 action, Q0 action, target,
identity checks, exponent, PB3 rows, replay, residual and projection.

The six in-memory mutations were submitted to the same validator and reached
these named rejection gates:

```text
literal coefficient  -> canonical_terms
conjugator letter    -> canonical_terms
frozen capture hash  -> capture_sha256
Q0 residual digest   -> q0_residual_digest
top-level terminal   -> terminal
downstream flag      -> downstream_flags
```

The designated v3 certificate records the raw/canonical digests, frozen input
pins, explicit top-level terminal, PB3 boundary/equivariance status, residual
receipt and all downstream false flags. The claim boundary is:

Artifact receipt (bytes / SHA-256):

```text
search/d972_r07_a0_psl504_member_payload_lift_v3.py       12557  6d6f8851c45fdcedb4a4caaf18af3d7aa67d345e315960f81fdd26aab93e0bb4
search/check_d972_r07_a0_psl504_member_payload_lift_v3.py 13799  d9d6a33885dbac620130e7e36b30a8d1810adec13d43ee9fd19b1a7833532289
search/certs/d972_r07_a0_psl504_member_payload_lift_v3.json 7544 a97b3081dfc4b23464f367effe60eda6535f745e823af8d21782ab49b5c4b37d
```

```text
PSL504 MEMBER core and canonical literal correction: cross-checked machine result subject to Sol audit
full-Q0 residual: materialised problem only
order-2016 and above: not decided here
A0, COMMON, compatible lift, fake, Ihara, verified: false/not declared
```

`verified=false`.
