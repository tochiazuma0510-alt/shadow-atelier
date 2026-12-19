# Luna reply 541 — PSL504 MEMBER payload lift

The pinned Task539 capture was used; closure was not rerun.

Commands, run sequentially:

```text
python -u search/d972_r07_a0_psl504_member_payload_lift_v2.py
python -u search/check_d972_r07_a0_psl504_member_payload_lift_v2.py
```

The producer and independent checker both succeeded. The capture pin was
3,799,820 bytes,
`0f5dba1c51e5a39c46fa8a4382e6ee084fc8d629666114fb40000c54c5c91bb2`.

Results:

```text
literal terms                 553
literal term SHA-256          1b21f56f2309793719a9b004df1b1a7b157bac413ede22edb5adc39b6b2ba142
maximum conjugator length     3
normalized exponent pair      (0,0)
PSL504 literal replay         PASS
Q0 residual support           82,965
Q0 residual SHA-256           922995928c0616177a0c6dff45b1b7366b07258c4f202409e3e97f5080cd60fa
Q0 coefficient distribution   {1: 40,794; 2: 42,171}
projection-to-PSL support     0
PB3 normal-map gate           PASS
mutation suite                6/6 PASS
```

The Q0 residual was materialised sparsely as the exact problem
`T_Q0 - A_g^Q0(z0)`, without enumerating Q0. All 44 compact seeds and all
553 literal conjugates passed the Q0 identity gate. The residual projects to
zero in the PSL504 quotient. This does not decide the residual equation.

Certificate:

```text
search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json
bytes  9701
sha256 29efa11882ba76798ab0e9ca39c86476429d7066c4b203200e40d182af0c15f2
```

Implementation hashes:

```text
producer d7a93f32c56c89eb57c047277693bbbef4c6e5d857ff4f0f3b875c0d32e08a00
checker  953363957744a69108bfb983d727d49ed6c5d213e76839f299aa72a27b2d3e01
```

The checker independently rebuilt the six substitutions, actor transport,
PB3 normal map, target, literal conjugates, PSL aggregate, and full-Q0
residual. It checked frozen hashes and rejected mutations of one literal
coefficient, actor/conjugator letter, frozen hash, residual digest, terminal,
and downstream flag.

```text
PSL504 MEMBER: CROSS-CHECKED
LITERAL PSL504 CORRECTION PAYLOAD: CROSS-CHECKED
Q0 ORDER-2916 RESIDUAL MATERIALISED: CROSS-CHECKED PROBLEM (not solved)
FULL Q0 COARSE MEMBER/NONMEMBER: NOT DECIDED
A0/COMMON/COMPATIBLE LIFT/FAKE/IHARA: NOT DECLARED
verified=false
```

`R07_A0_PSL504_MEMBER_PAYLOAD_LIFT_V1`
