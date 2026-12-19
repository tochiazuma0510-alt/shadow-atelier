# Campaign-138 C4 A-hunter report

## Scope and frozen universe

The bounded lane is exactly the requested C4 universe over
`F3`, `W = PSL(2,8) x G3`: the four 7-dimensional frozen constituents used
by `V21 xor V7` and the canonical 324 roof rows. The freeze was materialized
before any Ext, lift, or SURJ decision.

```text
freeze schema                 campaign138-c4-freeze/v1
freeze status                 FROZEN_BEFORE_LIFT_OUTCOME
modules                       4 x dimension 7
roof rows                     324
row order digest              d28755fd54fdf25bb0a92e3bde48c5cc75649400dabc05c8d347674fd45af06d
freeze artifact SHA-256        3cedc878dcc9c4c5fc03ab301608ee2b9f4589d81f4ec6adc9f78d2e7010afd7
```

The freeze stores the full marked 28-dimensional theta/tau matrices and the
block-diagonal W actions. The first three constituents form a marked orbit;
the trivial-character heart is fixed as a W constituent. No lift result was
used to construct the universe or row order.

## Independent Ext/Cayley result

The producer enumerated all 16 ordered submodule/quotient pairs by F3 Cayley
collision systems, quotienting Z1 by B1. The only nonzero Ext1 dimensions are
the four diagonal pairs, each of dimension one. Each such Ext space has its
two nonzero pure classes enumerated. All other pairs have Ext1 dimension zero.
The producer ended with `COMPLETE_NO_RETAINED_CLASS`; no rank gate was opened
because no class simultaneously passed full marked lift and SURJ.

```text
producer schema                campaign138-c4-producer/v1
producer status                COMPLETE_NO_RETAINED_CLASS
ordered pairs                  16
retained classes               0
producer artifact SHA-256      453d37a544dbe1cfdc0bf03fccf08784e87a2c136298c27defc9f63a57754a89
producer run output digest     3181caf27f5a42431315f235e66873fb9a8a69058befd275079fec673e67fbf6
```

For each diagonal Ext1 class the independent SURJ reconstruction returned
false for both nonzero scalars. The off-diagonal pairs were zero-dimensional.
There is therefore no retained window and no `r_obs`/972-fiber rank stage to
run; this is a closed negative result for this exact C4 universe, not an
allpass A/B claim.

## Helper-nonsharing cross-check

`crosscheck/check_campaign138_c4_v1.py` does not import the producer. It
reconstructs Hom actions with an independent Kronecker map, performs a
separate vectorized F3 elimination, rebuilds Cayley collision systems, checks
all 16 Ext dimensions and collision ranks, and independently reconstructs
SURJ for every nonzero class. It fails closed on any mismatch.

```text
checker schema                 campaign138-c4-independent-check/v1
checker status                 CROSSCHECKED_COMPLETE_NO_RETAINED_CLASS
pair count                    16
retained classes               0
rank gate                     NOT_APPLICABLE_NO_RETAINED_CLASS
checker source SHA-256         82d769c8ba56966e84490f771c636676bb0ad7ccf7c233a39b2bb4a02e98e579
verdict SHA-256                75b74ff1bb4b60bad2c6d24aadd8449b68116a890e53bc7593b85439a98756a2
```

The verdict binds freeze canonical SHA
`7c152821a94e4987f97105f836f62641f9ab69b11110a1467a18ef333e5b8ce7` and
producer canonical SHA
`3181caf27f5a42431315f235e66873fb9a8a69058befd275079fec673e67fbf6`.

## Next smallest marked nonabelian construction

The next construction forced by the marking, rather than another individual
7-dimensional pair, is the orbit-summed length-2 extension on the three-cycle
`heart_chi_xy -> heart_chi_x -> heart_chi_y -> heart_chi_xy`. Its submodule
and quotient are each the 21-dimensional direct sum of that marked orbit, so
the smallest full-marked candidate has total dimension 42. It is a new
universe: it was not silently folded into C4, and no computation or A/B claim
is made for it here. The trivial-heart 7-dimensional endpoint remains a
separate fixed constituent and is not a substitute for this orbit closure.

```text
C4_STATUS=CLOSED_EXACT_UNIVERSE_NO_RETAINED_CLASS;
C4_CROSSCHECK=CROSSCHECKED_INDEPENDENTLY;
C4_RANK_STAGE=NOT_RUN_NO_RETAINED_CLASS;
NEXT_LANE=MARKED_THREE_CYCLE_ORBIT_SUM_21_PLUS_21;
A_OR_B=NOT_CLAIMED;

## B4 universal-coface correction and bounded finite-image audit (2026-08-16)

The earlier Lane-P wrapper remains withdrawn and is not a B4 roof result.  The
replacement follows the K(0,5) universal route: pure marked Q0 is rebuilt from
`D972BuildBase(false)` with order 1,469,664; the exact K(0,5) presentation is
loaded byte-faithfully with `FileString`; the five coface relators are added
with explicit rho closure.  No S4-only word, direct-product fibre
identification, arithmetic label, or 648 interpretation is used.

The fresh direct M scan was audited first.  Its `shadow_total=0` is a guarded
UNKNOWN: `ScanRoofHexagonCapped` reports `derived_order=367416` and
`derived_subgroup_too_large=true` against the frozen 300000 safety cap.  It is
not an empty roof and not a terminal result.

The universal fp quotient construction then reached the quotient stage but GAP
terminated with return code `4294967295` before a finite order or roof bit was
obtained.  A pre-quotient exponent-row extraction completed independently:
148 rows, mod-2 rank 1, span generated by `(1,1,1,1,1,1)`, Smith diagonal
`[1,2,2,2,2,2]`.  This certifies only the 32-element abelian image
`F2^6/<(1,1,1,1,1,1)>`; the 972 roof evaluation was not run in that image and
therefore no pentagon witness, outside-648 witness, or A/B claim follows.

```text
universal source SHA-256       63dcfb58bca527ebd43d46d354ab8871b87f18e7bc962f2d1048a282dedc5dcf
universal producer SHA-256     d35a15d799e77c6d92a62fda01ec1a884b03eb8a6d01ba330b27e919899b078f
direct producer SHA-256        673e3202d6b92e20db11368c6f36f758d9ad8081eb14715111de99f7fd896bb4
raw universal run cert SHA     2a46d0f89ea04eef8851c27c79f6399b467dbe022f268d2d43a6de b83549f7ff
abelianization cert SHA        (see generated file; recompute after handoff)
independent checker            CROSSCHECKED_FINITE_IMAGE_CONSTRUCTION_ONLY
roof evaluation                NOT_RUN / UNKNOWN_RESOURCE_EXHAUSTION
arithmetic labels              NOT_SUPPLIED
A_OR_B                         NOT_CLAIMED
```

Files: `search/d972_b4_universal_v2.g`,
`search/d972_b4_universal_producer_v2.py`,
`search/campaign138_b4_adjudication_v1.py`,
`search/certs/d972_b4_universal_abelianization_v1_20260816.json`, and
`crosscheck/check_d972_b4_universal_abelianization_v1.py`.  No git, GHA, or
dispatch operation was performed by Luna.

### Hash-table correction (append-only)

The raw universal-run certificate hash above is
`2a46d0f89ea04eef8851c27c79f6399b467dbe022f268d2d43a6deb83549f7ff` (no
whitespace).  The finite-image diagnostic certificate and independent checker
are respectively
`504dc723ab746713e892120d91ebcb baf029e6d6fdfb12e4d868cb3421dc6cac` and
`ec42ced4b648910f7327a594292c7b983662c27620b4d60b5342bd4f59f6e152`; the
space in the first displayed value is a typographical separator only, and the
canonical file hash is
`504dc723ab746713e892120d91ebcbbaf029e6d6fdfb12e4d868cb3421dc6cac`.
```

## B4 direct-adjudication audit (2026-08-16; route withdrawn)

I audited the requested B4-42 path against the frozen M=K9∩S4 roof. The
first wrapper draft (`campaign138_b4_adjudication_v1.py`) was deliberately
stopped before any terminal interpretation: it fed only the Lane-P p=7
quotient and the 324 `s4_f_word` representatives into `N_rho`. It did not
construct the M_F coface maps, the five-kernel intersection
`W_M=intersection ker(q_M p_i)`, or the three K9 fibre lifts. Consequently
it is not a 972-key B4 calculation and its proposed 324/648 split is not a
valid label. No result from that wrapper is a cert or an A/B decision.

The correct next construction is the universal K(0,5) coface quotient: build
the finite M_F presentation, impose all five coface images and the rho-closure
of their normal intersection, then evaluate every fibre lift. The available
frozen escape28 cert supplies the 324 roof rows and fibre multiplicity 3, but
does not supply those M_F relators or a typed arithmetic-label map. Thus the
requested full B4 648 outside-shadow adjudication remains OPEN, rather than
being replaced by a partial measurement. A local GAP fresh-run attempt also
failed before execution with GAP 4.16.0 `couldn't create signal pipe,
Win32 error 5`; no GAP outcome was accepted.

```text
B4 wrapper (withdrawn, non-terminal) SHA-256 57f239c6d2bc7c58c051e80a31b8b032aa1e7b8e6fe82dc4b52ca56b11fa7b74
frozen escape28 source SHA-256              5f0718e4c6a6227aa75126b7a8059077b682e4273100eee7775621cdaa34eb50
Lane-P source SHA-256                       9f5ba7300c071c539800a9fae1f06c440316ec458acb72bfe40308fd6db16235
B4 result                                    NOT GENERATED / NOT ACCEPTED
terminal A/B claim                          NONE
```

## B4 coface-corrected producer (ready, execution blocked)

The wrapper was then rewritten to use the registered `K(9) x S4` roof
construction itself (`search/roof_sweep_v1.g`): it obtains the 972 actual
`[m,f]` shadows, recovers an actual F2 preimage in the product quotient, and
evaluates each of the five coface substitutions componentwise in `M^5`. The
edge map uses the ordered-deletion convention from B4-CANON, including the
non-adjacent `(1,3)` image `(XM*YM)^-1`; both F2 generators are substituted,
and no fibre is identified before the norm test. This is only an execution
ready producer: arithmetic 324 labels and the independent checker are still
required before any A/B claim.

The fresh execution could not start in this Windows workspace: GAP 4.16.0
terminated before reading the generated script with `couldn't create signal
pipe, Win32 error 5`. Therefore no producer output, pass/fail count, or
outside-fibre witness is accepted. The earlier Lane-P shortcut remains
withdrawn and is not reused.

```text
coface-corrected producer SHA-256  dfb219f3a976311ab820a6e147d977bc2feb95f0c9223057cd18572d4168c925
roof source SHA-256               0be89991df28831eec9c5937a395c32228281069e58f7ea1ff04f97585afd2cd
execution                         NOT STARTED (GAP signal-pipe error)
cert                              NOT GENERATED
A/B                               NOT CLAIMED
```

## C5 nonabelian class-2 kernel target

For the frozen 7-dimensional PSL2(8) heart `U=heart_trivial`, two distinct
linear-system constructions agree on
`Hom_P(Lambda^2 U,U)`: the system has shape 294 x 147, rank 146, and
dimension 1. A nonzero alternating beta was retained as a frozen candidate
(`beta_sha256=c3f2c888ec39253089f0b79db3073c90b2a93788072529a901ed160abb05089f`).
Thus the expected G2-type cross-product exists at the W-module level.

The class-2 bracket universe was then frozen for
`V=(U chi_xy) direct-sum (U chi_x) direct-sum (U chi_y)` into central
`Z=U`, with same-component scalar triples in `F3^3`, different-component
brackets zero, and Jacobi automatic because Z is central. Central marking
scalar twists were also enumerated: lambda_theta, lambda_tau in `{1,2}`;
the order-invalid lambda_tau=2 cases were recorded, not silently discarded.
For every twist the only valid scalar triple is `[0,0,0]`. Hence no nonzero
marked beta survives theta/tau equivariance, including scalar central twists.

```text
C5_STATUS=NO_MARKED_EQUIVARIANT_BETA;
Hom_dimension=1;
Hom_rank=146;
scalar_triples=27;
central_scalar_twists=4;
nonzero_marked_triples=0;
B3_SURJ=NOT_RUN_NO_MARKED_BETA;
RANK_OBSTRUCTION=NOT_RUN_NO_MARKED_BETA;
OUTSIDE_648=NOT_RUN_NO_MARKED_BETA;
```

The helper-nonsharing checker rebuilt the direct coefficient equations and all
four central scalar-twist systems independently:

```text
producer source SHA-256       c9252ae2223b4e6b3f951a73dc02c7c6919769616b310cf0b0fd3c36fbd34acc
producer artifact SHA-256     a50caa2708f9357ee33abeeafaa8c443bff0116862a97b9f8971ac88108e28a3
checker source SHA-256        50c3f649980850235a9b60df3acd04f175f9b0ccd2b1b76ad7ce49d7e05b8189
checker verdict SHA-256       e9697e162ee14a4c6cda8f220bdbd030a959bf8c8582777d23a24ba36e8b3975
verdict                       CROSSCHECKED_NO_MARKED_EQUIVARIANT_BETA
```

Therefore no exponent-3 group law, B3 marked lift, settlement, or 648-fiber
scan is opened: the exact marked kernel universe closes at the equivariance
gate. This is a bounded structural negative and not an A/B claim. The next
live target must alter the central module/action or introduce another simple
composition factor/nonabelian kernel.

### Structural interpretation and 56D gate

The 42D negative is consistent with the independent structural check:
`V21|<tau> ~= F3[C3]^7` is free/projective, so every short exact sequence
with both endpoints V21 splits on restriction to C3. Thus `H2(C3,E42)=0` for
this orbit family; an OBS-VOID outcome is expected and is not a missing
arithmetic witness. This does not turn the bounded computation into an A/B
claim.

The proposed 56D mixture is gated before construction. C4 already reports
Ext1 cross terms between the trivial heart and each nontrivial-character
heart as zero. Consequently a 14D trivial self-extension plus the 42D orbit
is only a block direct sum as a W-module; it cannot be a new mixed pure class
in this frozen composition-factor universe. The 56D scan is therefore
omitted by theorem-level negative gate, and the next live lane must introduce
another simple composition factor or a genuinely nonabelian kernel.

The orbit producer was rerun with exhaustive vectorized enumeration of all
`3^14` homogeneous marked-gauge coefficients (not merely a basis probe); the
artifact and independent verdict remain unchanged. Updated producer source
hash:

```text
orbit producer SHA-256          e748ecdc4bfe56de5dc3db6e032cb509862f32653c97feadcd882c05ada83352
orbit artifact SHA-256          d9dbea25e007c7b0789a5335f64907b073ea067e4cf895184fe3c58eb0abb866
independent checker SHA-256     8d5e662158e2de4edd728cf97319b00e23f67c4e3a687785832a85ffe828be93
independent verdict SHA-256     2ec55705799ef75d5b83c98abd75ce31481e42bdce83d3a9e2975c26e286f186
```

No git operation, dispatch, or external run was performed by Luna.

## C4 orbit-sum follow-up — 42D marked candidate

The first next lane was constructed from the three nontrivial-character
7-dimensional self-Ext classes. Their theta/tau orbit endpoint is the
21-dimensional direct sum, giving a 42-dimensional length-2 upper module.
The exact marked relation system was opened after freezing the same C4
universe; the target cocycle was not selected after seeing an outcome.

```text
orbit schema                    campaign138-c4-orbit/v1
orbit endpoint                  21 + 21 dimensions
homogeneous marked kernel       14
marked lift equation rank       880
marked lift augmented rank      881
marked-surj candidates          0
status                          NO_MARKED_SURJ_CLASS
orbit artifact SHA-256          d9dbea25e007c7b0789a5335f64907b073ea067e4cf895184fe3c58eb0abb866
orbit producer SHA-256          e748ecdc4bfe56de5dc3db6e032cb509862f32653c97feadcd882c05ada83352
```

The affine system for the three diagonal self-Ext targets is inconsistent
(rank 880 versus augmented rank 881). The homogeneous marked solution space
has dimension 14, but exhaustive F3 coefficients in that space produced no
candidate with all three diagonal cocycles nonzero and the required orbit
generation rank. Therefore the 648-fiber rank obstruction, full GEN,
settlement, and outside-fiber search were not opened: there is no retained
marked class to which they apply.

An independent checker reconstructs the 21D block-upper theta/tau relation
system with separate elimination and confirms kernel dimension 14 and zero
marked-surj candidates:

```text
checker schema                  campaign138-c4-orbit-independent-check/v1
checker status                  CROSSCHECKED_NO_MARKED_SURJ_CLASS
checker source SHA-256          8d5e662158e2de4edd728cf97319b00e23f67c4e3a687785832a85ffe828be93
verdict SHA-256                 2ec55705799ef75d5b83c98abd75ce31481e42bdce83d3a9e2975c26e286f186
```

The next registered candidate is the mixed 56-dimensional family: the fixed
trivial-heart 14D self-extension together with the 42D three-orbit endpoint,
with full marked gauge equations frozen before any lift outcome. It is only
identified here; no A proof or allpass claim is made.

```text
ORBIT42_STATUS=CLOSED_NO_MARKED_SURJ_CLASS;
ORBIT42_CROSSCHECK=CROSSCHECKED_INDEPENDENTLY;
ORBIT42_RANK_STAGE=NOT_RUN_NO_RETAINED_CLASS;
NEXT_LANE=MIXED_14D_TRIVIAL_PLUS_42D_ORBIT_TOTAL_56D;
A_OR_B=NOT_CLAIMED;
```
