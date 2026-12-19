# B4 typed 6/158 bundle v2 — implementation handoff

This handoff adds a stricter, fail-closed receipt lane.  It does not claim
B4-A, B4-B, global survival, or an Ihara conclusion.

## New files

* `search/d972_b4_typed_bundle_v2.g`
  (`SHA-256 ce94ada303086d365c42474a9f3fbe7dc7d9c75545ec24e8be1f9a4d08fc3d74`)
  is the GHA producer.  It loads the current worker and `stage2_k05.g`,
  reads the direct canonical 6/158 JSON, and emits a receipt plus a separate
  raw certificate.  It never uses 5/141 or 61/100 as a presentation.
* `search/check_d972_b4_typed_bundle_v2.py`
  (`SHA-256 0f1899d576c19a7199a9647df133387a10dee31184af77df0d262f23d7962faf`)
  is an independent Python checker.  It does not import the producer.  It
  reads the raw certificate file, checks its byte SHA against the receipt,
  and supports a flattened GHA artifact by basename-sibling resolution.

## Bound facts and gates

1. `check_d972_b4_typed_bundle_v2.py:141-231` parses the stage-2 marked
   labels, sphere rows, and `rho(x_ij)=x_{i+3,j+3}` shift.  It derives
   `[-6,-5,-3],[3],[5],[-3,-2,-1],[-5,-4,-1],[1]`, pins the stage-2 source
   SHA, and rejects the legacy inverse-order spelling.  The producer repeats
   the free-word replay at `d972_b4_typed_bundle_v2.g:121-159,314-343`.
2. The producer authenticates the direct source and independent word/key
   artifact at `:194-252`; the checker replays the same source, 158 rows,
   972 rows, 972 unique typed keys, and 486 duplicate pairs at
   `check...py:241-367`.  Relator/key digests are pins, not sufficient
   certificates by themselves.
3. K(0,5)'s canonical 18 prefix is checked in the actual K05 image at
   `d972_b4_typed_bundle_v2.g:314-343`: every row is replayed at all five
   rho powers and all six generators are replayed through rho five times.
   The Python checker requires the corresponding raw per-row replay records
   at `check...py:467-499`.
   The 28 marked Q0 seeds are separately emitted and checked as raw rows and
   actual pure-image identities (`d972_b4_typed_bundle_v2.g:368-382`,
   `check...py:538-558`); this is not silently identified with the named M
   intersection.
4. The direct 28-seed plus five current-rho blocks are compared row-by-row at
   producer lines `348-363` and checker lines `421-506`.  The A.18 maps are
   represented as literal F6 substitutions, not just names.  The checker
   deliberately requires a separate `a18_to_block_certificate=PROVED`; the
   producer emits `PROVED` only after a unique row-by-row K05 match and emits
   `MISSING` otherwise.
5. The finite worker base and its actual component permutation images are
   retained at producer lines `374-414,474-495`.  The receipt distinguishes
   the B3 marked kernel from the PB4/B4 core: `M=K^(9) intersect N_S4` has a
   separate named-intersection gate, while B4/S4 normality belongs only to
   the later coface/core object.  The checker enforces that typing at
   `check...py:375-420` and rejects a missing named-intersection proof.
6. The producer preserves all 972 scan rows, including unsettled rows, at
   `:390-418`; it does not silently filter on `settled`.  The checker needs
   raw per-row settled/onto/condition-I/condition-II proof objects and exact
   source/target fiber completeness at `check...py:507-567`.  The current
   worker scan does not provide the required complete typed certificate.
7. The unconditional PENT-FORM' word is evaluated directly in K(0,5), with
   `x15=x51` and
   `f(x45,x34)^-1 f(x12,x15)^-1 f(x23,x34) f(x45,x51) f(x12,x23)`, at
   producer lines `426-466`.  It is compared with the reverse-rho norm only
   in the actual K05 image.  The checker requires all 972 raw D-tilde rows
   and equality evidence at `check...py:568-596`; it never assumes a norm
   digest is the paper pentagon.
8. B4/S4 core, normality, and stability are a separate required raw gate at
   `check...py:597-613`.  The producer emits this as missing.  No fixed-U
   all-pass is promoted.

## Static checks performed

```
python -m py_compile search/check_d972_b4_typed_bundle_v2.py
python search/check_d972_b4_typed_bundle_v2.py --selftest
```

Result: `D972_B4_TYPED_BUNDLE_V2_SELFTEST_PASS`.

No local production GAP or heavy computation was run.  The new GAP file has
not been treated as executed evidence; its GHA receipt must pass the
independent checker before any local fact is accepted.

## GHA dispatch preamble

The parent can run the generic GAP runner with a preamble equivalent to:

```
D972_B4_TYPED_OUTPUT := "ci/out/d972_b4_typed_bundle_v2.json";;
D972_B4_TYPED_CERTIFICATE := "ci/out/d972_b4_typed_bundle_v2_certificate.json";;
D972_B4_TYPED_SELFTEST := 0;;
Read("search/d972_b4_typed_bundle_v2.g");;
```

For the light API smoke only, use `D972_B4_TYPED_SELFTEST := 1;;` and the
same `Read` command.  After the production run, invoke the independent
checker with:

```
python search/check_d972_b4_typed_bundle_v2.py \
  --receipt ci/out/d972_b4_typed_bundle_v2.json \
  --certificate ci/out/d972_b4_typed_bundle_v2_certificate.json \
  --output ci/out/d972_b4_typed_bundle_v2_check.json
```

The expected result for the present implementation is fail-closed
`UNKNOWN_TYPED_BUNDLE`, because the raw receipt intentionally leaves the
named M intersection, A.18 identification, full settled fibers,
arithmetic/outside labels, and B4/S4 core unproved.  A checker exit 0 is
reserved for a future `LOCAL_TYPED_RECEIPT_CROSSCHECKED` receipt and still
sets `global_survival=UNKNOWN`.
