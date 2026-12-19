# Luna reply 157dh - B34 positive-first checked-write repair

Date: 2026-08-18

## Verdict

```text
B34_Q3_CHECKED_WRITE_REPAIR_READY_FOR_GHA
```

GHA canary `32132850360` stopped before mathematics because the optional GAP
IO package was unavailable. The 157de positive-first lane now has no dependency
on that package. Only the five authorized files were touched; 157da/157dg,
workflows, and frozen mathematical inputs were not edited. No local GAP,
Python, Git, or GHA command was run for this repair.

## 1. Core-only checked write

`D972B34Q3CheckedWrite(path,obj)` now performs this exact sequence:

1. construct `canonical JSON + "\n"` once as `expected`;
2. open the final path with `OutputTextFile(path,false)`;
3. disable print formatting and write exactly `expected`;
4. close the stream;
5. read the final path with `StringFile(path)`;
6. fail closed unless the readback equals `expected` byte-for-byte.

There is no `LoadPackage("io")`, `IO_rename`, temporary output path, rename,
or shell file operation in the producer. This policy is a closed-write/readback
check; it makes no atomic-replacement guarantee.

All checkpoint, resource-failure, and terminal-artifact calls use the same
checked writer. The smoke test writes two different canonical receipts in
succession to the same final path, checks that the second value replaced the
first, checks exact readback, removes the smoke file, and binds a producer-side
count of one before printing exactly:

```text
D972_B34_Q3_CHECKED_IO_SELFTEST_PASS backend=OutputTextFile replace=true readback=true
```

## 2. Driver fail-closed contract

The thin driver still creates `ci/out` before loading the producer. In self-test
mode it requires both the exact marker binding above and producer-side count
`1` before invoking the independent Python self-test.

In full mode `Read(producer)` is sequenced before artifact read, Python checker
invocation, sentinel inspection, and the driver success marker. Consequently a
producer error, partial write, or failed byte readback aborts the GAP driver;
such a run cannot invoke the Python full checker and cannot emit
`B34_Q3_GHA_DRIVER_PASS mode=full`.

## 3. Mathematical freeze and checker delta

The old producer was reconstructed in memory from the repaired source by
reversing only the checked-I/O identifiers, function body, smoke strings, and
five writer call sites. The reconstructed file had 75,074 bytes and SHA256

```text
da8ac931528db30172505acf5041320b5faf83b24608c756b6ff3d35161effc8
```

which is exactly the frozen pre-repair producer hash. Thus PB4/PB3 construction,
the complete `6 x 27 = 162` universe, gate order, terminal meanings, caches,
and performance limits are byte-identical outside the authorized I/O slices.

For the 157dh checked-write repair itself, the Python checker changed in exactly
one place: its embedded producer SHA pin. Replacing that pin by the old pin in
the 157dh snapshot reconstructed the exact old checker SHA

```text
187b1fb9e1f58622910c94f3ab10bf31d1082f7f05dc02da31bd2c7e68e5c970
```

at the unchanged 88,769-byte length. No checker predicate changed in 157dh.
The later 157dj repair then changed only the one-based pc-unit checks and their
rank-2 regression canary; it did not change the producer or any finite-search
predicate. Likewise,
reversing only the two pins and checked-marker binding in the driver reconstructs
its exact old SHA `f2cd87c2912eaaf07af285109da9106bb372f3bd4c1b0cf4dec850b0036c0de6`.

## 4. Static audit

Read-only PowerShell scans, without executing GAP or Python, established:

- producer forbidden counts are zero for IO-package load, `IO_rename`, `.tmp`,
  old atomic-writer identifiers, and `Exec(`;
- there is one checked-writer definition and five call sites;
- `expected -> OutputTextFile -> PrintTo -> CloseStream -> StringFile -> exact
  equality` occurs in that order, once;
- the smoke path receives exactly two checked writes;
- the exact marker literal occurs once in the producer and once in the driver,
  and the producer increments its marker count once;
- driver full-mode order is producer read, artifact read, checker invocation,
  then success marker;
- all four pre-existing authorized files have no trailing whitespace, conflict
  marker, or missing final newline.

The task simultaneously prohibited Git and requested `git diff --check`, so no
Git command was run. The equivalent whitespace/conflict/final-newline scan above
passed. Under the later 157dj authorization, the corrected checker self-test
passed in 5.0 seconds with `mutations=8`, `orientation_canaries=1`, and
`inverse_pair_canaries=2`.

## 5. Final files and hashes

| File | Bytes | SHA256 |
|---|---:|---|
| `search/d972_b34_q3_positive_first_v1.g` | 75,025 | `a93760fe6f766de2363260e04d373374c856d018c8f04d720ea8904bf42c9d48` |
| `search/check_d972_b34_q3_positive_first_v1.py` | 90,196 | `43ac9ea69556715148c67922a2a69eba9964c6c66dbcc9578cb27d51e64fe1ab` |
| `search/d972_b34_q3_positive_first_driver_v1.g` | 5,862 | `64fabd0e97c6951d2ce4a242f5d89a26b4c5eacecfbfa524c2e8d077f726e633` |
| `sol/luna_reply_157de_b34_q3_positive_first.md` | 10,116 | `d2f1277349d4afe0e05b1b1baaccd9997760ad7fac9884da300aeb37794bc234` |

The new 157dh reply is intentionally not self-hashed inside itself; its final
hash can be taken after this file is closed.
