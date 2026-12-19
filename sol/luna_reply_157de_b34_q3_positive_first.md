# Luna reply 157de — PB4/PB3 q=3 positive-first fast lane

Date: 2026-08-18

## Verdict

```text
B34_Q3_POSITIVE_FIRST_READY_FOR_GHA
```

The independent positive-first producer, checker, and same-job driver are
implemented in the four authorized new files. The frozen 157da files and all
workflows were not edited by this task. No local GAP, Git, GHA, workflow run, or
heavy/parallel Python was used.

## 1. Exact PB4/PB3 construction

Production makes exactly one heavy quotient call:

```gap
PqEpimorphism(p4.group : Prime:=3,ClassBound:=4,Exponent:=3)
```

The producer requires ANUPQ 3.3.3, exponent three, and returned class at most
three. The class-four request is terminal by the pinned Levi–van der Waerden
exponent-three class theorem. There is no PB3 Pq call.

The PB4 marked order is `(12,13,14,23,24,34)`. Pi3[3] is recovered from the
endpoint image at indices `[1,2,4]`. The producer constructs the strand-four
deletion homomorphism, the literal inclusion homomorphism, and checks deletion
after insertion on every Pi3 pc generator. It exports both homomorphisms
losslessly and binds

```text
i^-1 N_4(3)=N_3(3).
```

The checker independently replays both pc homomorphisms, all marked bindings,
and their composition. Thus Pi3 is not inferred from a separate or heuristic
quotient.

No Q5, Pi5, PB5 pc table, PB5 map certificate, K5 group map, or typed d2 is
constructed. The common formula manifest still reconstructs the finite
PB3/PB4/PB5 word formulas and has the unchanged cross-language digest

```text
b43284edac5b4dae945bb3b30ac0f177dc47df8724cb32acd6057b26d82a27ef
```

but no PB5 quotient is requested from it.

## 2. Extensional identity with the frozen direct route

The producer reconstructs the same actual coarse Q0 and six-generator Q4,
the same no-common-C3 direct pullbacks, the same order-27 coarse-trivial fibre,
and the same normalized GT-compose orbit `n=0..9`. The preregistered universe is
exactly

```text
{1,2,4,5,7,8} x {1..27} = 162.
```

The copied-and-renamed direct engine retains, in the same order:

1. roof equality;
2. original/non-gentle charmingness in the fine direct product;
3. both hexagon gates;
4. the direct ordered A.18 pentagon in coarse Q4 and Pi4[3];
5. onto Q0 and B2;
6. structural Q4/Pi4 settlement and its positive-only global assertion.

It also retains the 972-key cache, fixed word-context caches, onto/settlement
caches, bounded per-step canonicalization, lazy candidate materialization, and
first-witness exit. Dtilde remains nullable diagnostic-only.

The receipt binds the mathematical-predicate snapshot

```text
search/d972_b345_q3_chief_v1.g
459c9b1728316a064644ce2e658c0e09dd06b0722fab3e767aaf6f51ebb91d45
```

and its checker SHA `9864e55f6e0ee1ae8100788e5ba127ef95bffd62535c3aa23a192cde6109cfcb`.
The live 157da producer path has since received a separate I/O/logging-only
successor. Therefore `459c...` remains the semantic reference in the receipt,
but this lane does not load or runtime-hash-reject that live path. Every actual
runtime input—row18 v2 producer/checker/core, phase2b receipt, word artifact,
and the unchanged frozen checker—is still locally SHA-checked. The new checker
also hard-pins the new producer itself.

## 3. Terminals and claim boundary

Only these terminals are admitted:

```text
B34_Q3_TYPED_SIGN_EXACT_WITH_WORD_CORRECTION
B34_Q3_DIRECT_162_NEGATIVE_NEEDS_B5_D2
B34_Q3_UNKNOWN_RESOURCE
```

The first has the same finite-stage outside typed-lift meaning as frozen
157da's positive terminal. The receipt and checker bind this bridge explicitly.
The second requires all 162 candidates and an empty independently reconstructed
settled bitset; it says only that PB5 typed d2 is next. It is neither a finite
obstruction nor an A/B decision. The resource token is restricted to a failed
PB4 ANUPQ call and carries no direct verdict.

The producer emits and flushes exactly one stable branch line after the scan:

```text
D972_B34_Q3_DIRECT_SCAN_RESULT result=first_typed_witness ...
D972_B34_Q3_DIRECT_SCAN_RESULT result=all_162_negative evaluated=162 next=PB5_typed_d2
```

## 4. Independent checker

The Python checker imports neither GAP nor the producer. It independently
reconstructs and checks:

- the presentations, braid kernel certificates, face/coface formulas, and
  canonical formula digest;
- P/G9/H9 membership, P perfectness, the H9 Nakayama certificate, and the
  no-common-C3 conclusion;
- both Pi4/Pi3 pc collectors and the endpoint retraction;
- exact B2 order 27 and equality with all exported correction values;
- the normalized order-nine orbit and every 27-fibre rebase;
- every evaluated roof/charming/hexagon/pentagon/onto/settled bitset;
- positive inverse settlement certificates or the complete empty negative
  settled bitset;
- the bidirectional terminal mapping and absence of PB5/typed-d2 payloads.

It uses bounded enumerations only for P (504), G9 (2916), and B2 (27), and does
not build a large Cayley table or rerun ANUPQ.

The later 157dj audit repaired a checker-only indexing defect shared with the
B345 lane exposed by run `32134100496`: `PcCollector.unit` is one-based, while
the Pi4 settlement and endpoint loops had supplied zero-based indices. The
checker now factors the two inverse-map checks, validates both homomorphisms,
tests both composition orders against `unit(idx + 1)`, applies the same index
rule to endpoint deletion-after-insertion, and makes `unit` fail closed outside
`1..n`. The producer, 162 candidates, and all mathematical predicates are
unchanged.

After adding a rank-2 elementary-abelian identity/noninverse regression, the
authorized corrective lightweight checker self-test passed:

```text
D972_B34_Q3_CHECKER_SELFTEST_PASS mutations=8 orientation_canaries=1 inverse_pair_canaries=2 formula_sha256=b43284edac5b4dae945bb3b30ac0f177dc47df8724cb32acd6057b26d82a27ef
```

Elapsed wall time was 5.0 seconds.

## 5. Checked checkpoint and same-job driver

GHA canary `32132850360` established that the optional IO package is unavailable
on the actual GAP 4.16.0 runner. The repaired producer therefore uses GAP core
only: it constructs canonical JSON plus one newline once, opens the final path
with `OutputTextFile(path,false)`, disables formatting, writes the exact byte
string, closes the stream, reads the final path with `StringFile`, and fails
closed unless the readback is byte-for-byte equal. This is a checked closed
write, not an atomicity claim.

The self-test performs two real checked writes to the same fixed smoke path,
reads back the second exact canonical JSON plus newline, proves it differs from
the first value, removes the smoke file, and emits exactly once:

```text
D972_B34_Q3_CHECKED_IO_SELFTEST_PASS backend=OutputTextFile replace=true readback=true
```

The driver creates `ci/out` before reading the producer and requires the exact
checked-write marker binding and producer-side count one in self-test mode. It
SHA-pins producer/checker, accepts exactly one literal-true mode, uses fixed
log/sentinel/artifact names, requires Python exit zero and exactly one checker
marker, then emits:

```text
B34_Q3_GHA_DRIVER_PASS mode=selftest
B34_Q3_GHA_DRIVER_PASS mode=full artifact_sha256=<sha256>
```

In full mode `Read(producer)` must return successfully before the driver reads
the artifact or invokes the Python checker. Thus a partial write, readback
mismatch, or any earlier producer error cannot invoke the full checker and
cannot emit the driver success marker.

## 6. Performance contract and estimates

The production receipt enforces:

```text
PqEpimorphism calls       1, PB4 only
PB3 Pq calls              0
PB5 constructions         0
AbelianInvariants calls   0
Elements calls            1, proved order-27 kernel only
global Q4 IsBijective     0 negative / 1 positive
global Pi4 IsBijective    0 negative / 1 positive
```

The canary consists of formula reconstruction, two tiny checked replacement writes, the
small B(2,3) ANUPQ canary, and the 5.0-second checker self-test. A 20–30 minute
CI timeout is ample for setup variance.

The full run's sole new dominant operation is PB4 ANUPQ on 6 generators and 11
relations, replacing PB5 ANUPQ on 10 generators and 35 relations. After that,
only Pi4/Pi3 collectors and the bounded 162 scan run. This is source-based
evidence for a material reduction, not a measured runtime guarantee; a
240-minute first-run timeout is a conservative fail-safe. A negative result
does not trigger any PB5 continuation in this lane.

## 7. Files and hashes

| File | Bytes | SHA256 |
|---|---:|---|
| `search/d972_b34_q3_positive_first_v1.g` | 75,025 | `a93760fe6f766de2363260e04d373374c856d018c8f04d720ea8904bf42c9d48` |
| `search/check_d972_b34_q3_positive_first_v1.py` | 90,196 | `43ac9ea69556715148c67922a2a69eba9964c6c66dbcc9578cb27d51e64fe1ab` |
| `search/d972_b34_q3_positive_first_driver_v1.g` | 5,862 | `64fabd0e97c6951d2ce4a242f5d89a26b4c5eacecfbfa524c2e8d077f726e633` |

Static scans found no `RenameFile`, stale B345 mode/output, unsupported B34
terminal, PB5 Pq call, Pi5 pc receipt, or PB5 map construction in the new lane.
They also found no IO-package load, `IO_rename`, temporary-rename path, or
atomicity claim in the repaired producer. The only post-157dh checker predicate
change is the 157dj one-based pc-unit repair and its bounded regression canary;
the driver changed only its checker SHA pin. The only source `Elements` call is
the proved order-27 correction kernel.

## 8. Generic `gap-run.yml` inputs

Canary:

```powershell
gh workflow run gap-run.yml --ref <COMMIT_SHA> `
  -f script=search/d972_b34_q3_positive_first_driver_v1.g `
  -f 'preamble=D972_B34_Q3_SELFTEST:=true;;' `
  -f out_dir=ci/out `
  -f timeout_min=30 `
  -f with_pquot_packages=true
```

Full:

```powershell
gh workflow run gap-run.yml --ref <COMMIT_SHA> `
  -f script=search/d972_b34_q3_positive_first_driver_v1.g `
  -f 'preamble=D972_B34_Q3_RUN:=true;;D972_B34_Q3_OUTPUT:="ci/out/d972_b34_q3_positive_first_v1.json";;' `
  -f out_dir=ci/out `
  -f timeout_min=240 `
  -f with_pquot_packages=true
```

Artifact:

```text
ci/out/d972_b34_q3_positive_first_v1.json
```
