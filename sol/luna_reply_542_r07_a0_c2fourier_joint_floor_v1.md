# Luna Task542 — joint C2^2 Fourier floor

指定4成果物のみを作成しました。Task540/v439、Task539/Task541、v397/v411、Task538入力をSHA-256で固定し、44-relator digest `7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8` を要求しています。Q1 は `PSL(2,8) x F2^2` (order 2016) で、degree-36 parity `(0,1,1)`, `(1,0,1)`、6 occurrence 行列と逆輸送、純A最短語を導出・再評価しました。

Commands (sequential, one Python process at a time):

```text
python -m py_compile search/d972_r07_a0_c2fourier_joint_floor_v1.py
python -u search/d972_r07_a0_c2fourier_joint_floor_v1.py
python -m py_compile search/check_d972_r07_a0_c2fourier_joint_floor_v1.py
python -u search/check_d972_r07_a0_c2fourier_joint_floor_v1.py
```

Producer terminal was `ORDER_2016_JOINT_MEMBER`: source rank 54, exhausted rank 1509, action attempts 6036, row insertion attempts 6168 (parent-approved three separate source-character closures), physical image rank 1254, target remainder 0. Runtime was 588.56 s; peak observed RSS was about 404 MB. The literal positive payload has 2247 nontrivial terms and 3936 combined four-sector terms. Q1 replay and normalized exponent `(0,0)` passed. The Q0 degree-36 sparse residual has support 511576, coefficient distribution `{1:255518, 2:256058}`, SHA-256 `19e8f27d5c655f8043d82ebc9546b57940b4b842bf6b569da994cb7f8ec89dd9`, and parity-based projection to Q1 support 0.

The independent checker (no producer import; alternate stack enumeration) completed before the final static-gate edits with: `ORDER_2016_JOINT_MEMBER`, Q1 group size 504, literal terms 3936, Q0 support 511576, the same residual digest, projection support 0, and mutation suite `3/3 PASS`. A final checker rerun is pending coordination because another heavy local Python job was active; no claim is promoted beyond the recorded producer/checker evidence. The final checker source includes exact frozen-input/cert pins, literal digest and certificate-field validation, parity Q1 projection, and actual payload mutation rejection.

Artifacts:

```text
search/d972_r07_a0_c2fourier_joint_floor_v1.py
  bytes 26235, sha256 6201AE0B5C1D648529AC648A574C5096B8088FE341423724556860D9D3F23FBA
search/check_d972_r07_a0_c2fourier_joint_floor_v1.py
  bytes 8539, sha256 ABD8279E14B673AD1E1B197A9A29BB1ECEFE5546762A81D314D50CCF89D90DD0
search/certs/d972_r07_a0_c2fourier_joint_floor_v1.json
  bytes 3954347, sha256 E55B7DFA5A0876054B05259F115266C0B2651431F1F2670EFE85E9B34C94222B
```

PSL504 TRIVIAL FLOOR: CROSS-CHECKED MEMBER; Task541 pinned literal payload
ORDER-2016 JOINT NONTRIVIAL FLOOR: MEMBER candidate; producer and checker replay agree (final static-gate rerun pending)
ORDER-2016 FULL FLOOR: MEMBER candidate only; independent final rerun pending
ORDER-54432 / FULL Q0: NOT DECIDED
A0/COMMON/COMPATIBLE LIFT/FAKE/IHARA: NOT DECLARED
verified=false
