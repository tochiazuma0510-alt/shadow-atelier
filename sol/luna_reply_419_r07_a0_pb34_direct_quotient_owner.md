# Luna reply 419 — fresh PB3/PB4 direct-quotient A0 owner

Implemented the four authorized versioned outputs:

1. `search/d972_r07_a0_pb34_direct_quotient_owner_v1.py`
2. `crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v1.py`
3. `search/d972_r07_a0_pb34_direct_quotient_owner_gha_driver_v1.g`
4. this reply

The owner is fresh and positive-first. It byte-pins task413/v2, the task418
PB4 split certificate, and the frozen q3 receipt. Literal corrections are
materialized by the authenticated task413 occurrence owner, retaining the
three block tags, then sent through blockwise `Q3,Q3,Q4cen`; normalized
exponents remain separate. The old PB3/PB4 translated closures and the
129-MB task416 checkpoint are not called or decoded. The finite preflight
checks the actual E3/E4 split without matched-group BFS. Incomplete action
schedule is typed `UNKNOWN_RESOURCE`; no negative or fake/Ihara/lift claim is
emitted, and `COMMON_CANDIDATE` is never promoted to `COMMON_WORD`.

The helper-nonshared checker independently reconstructs the PC/coarse split,
the sparse v401/v402 maps, the six action substitutions, terminal claim
boundary, and certificate pins. It does not import the producer.

Bounded local gates:

```text
python search/d972_r07_a0_pb34_direct_quotient_owner_v1.py --mode FIXTURE
R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V1 FIXTURE_PASS
producer fixture wall time: 0.671703 s

python crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v1.py --self-test
R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_PASS wall_seconds=0.602276 gates=3
checker fixture wall time: 0.891900 s

python -m py_compile search/d972_r07_a0_pb34_direct_quotient_owner_v1.py crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v1.py
```

No actual A0 run, checkpoint decode, workflow edit, commit, push, or GHA
dispatch was performed. The literal GHA driver starts a fresh run with a
9000-second and 5.7-GB RSS cap, tees live progress, and writes a checkpoint
on resource interruption. Conservative estimate: runtime bootstrap plus
the first bounded 44-correction pass is expected to fit within roughly
15–30 minutes and 5.7 GB RSS; this is an estimate, not a completed run.

Pins:

- task413/v2: 26148 bytes,
  `72cb540056bd812d466e22f90f8ed048b9cfe4821806b0a9e0cab82059c1b403`;
- q3 receipt: 231570 bytes,
  `3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72`;
- task418 PB4 certificate: 3774 bytes,
  `e1588853db01d196a9bf60ed29d3073bdc71ad25f2aca4c706e51f6f593b4866`;
- producer: 27457 bytes,
  `1907cb7f7468966d7540de0c8f387bc1b7dd63a389b0e1232c65b78cfa01de6d`;
- checker: 5912 bytes,
  `d16d002444757b67ebc6ce17ffe8cd94014ab101a82d6ac745ff5dfd8216f21d`;
- GHA driver: 2902 bytes,
  `0ea54fe104639b67d0a9af237d87d2310392084a952f058b0ef77deea855f149`.
