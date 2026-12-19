# B4 158 typed audit: 5/141 AutomaticStructure and 61/100 Tietze

Date: 2026-08-17.  This is a static/GAP-free audit; no local production GAP
was started.  The audited AutomaticStructure run is GHA run `31952681960`,
head `611a303338411d201762279d78d3855bdb7bee74`.  At the audit query its job
was still `in_progress`, so no run receipt or AutomaticStructure result is
used here.

## Verdict

Neither lane is a typed B4-A/B result.  Both bind the same frozen local
F6-word/artifact data, but neither binds that data to the current PB4
construction (`M`, the A.18 cofaces, the B4/S4 core, or complete settled
reduction fibers).  The strict global status therefore remains `UNKNOWN`.

The new independent checker is
`search/check_d972_b4_158_typed_static_audit_v1.py` (SHA-256
`1fd8c1a0553af7165add1ed35c5a3860b6aed8f9fa67840782ae6ef7cc773968`).  It
uses only Python stdlib, has a toy selftest, and writes no repository output.
The selftest passed; the exact audit passed under `%TEMP%` with schema
`d972-b4-158-typed-static-audit/v1`, `relators=158`, `norms=972`, `486`
distinct F2 words each occurring exactly twice, and empty norm rows `[0,891]`.

## The rho metadata trap is real

The current v2 input is not identified safely by the 158 relator digest alone.
The independent audit checks the following source-level derivation:

* `search/probe/hsp7_gap_v1/stage2_k05.g:27-29,65-86` fixes the generator
  order `(X12,X13,X14,X23,X24,X34)`, the sphere rows, and
  `rhoImages=[x45,X14,X24,x15,x25,X12]`.
* Therefore `x45=(X14 X24 X34)^-1` gives `[-6,-5,-3]`, while
  `x15=(X12 X13 X14)^-1` and `x25=(X12 X23 X24)^-1` give
  `[-3,-2,-1]` and `[-5,-4,-1]`.  This is exactly the current v2
  `rho_words` in `search/certs/d972_b4_p2_magnus_input_v2_20260816.json`.
* The 158 input has rows `0..17` followed by seeds `18..45`; rows
  `18+28*t .. 18+28*(t+1)-1` are exactly the current-rho^`t` images for
  `t=0..4`, including duplicate rows.  Thus the *syntactic* `18+5*28`
  layout passes independently.
* The legacy v1 JSON has the same `all_relators_sha256`
  (`12fc1146...fccd2e`) but the old rho metadata
  `[-3,-5,-6],[-1,-2,-3],[-1,-4,-5]`; its tail does **not** reproduce the
  28-by-5 orbit.  A relator SHA gate alone cannot see this semantic change.

The checker records this as `rho_matches_sphere_hurwitz_source=true`,
`tail_18_plus_28x5_current_rho_layout=true`, and
`legacy_tail_orbit_under_legacy_rho=false`.  It intentionally does not claim
`rho^5=1` in the free F6 group: that identity is a quotient/K(0,5) fact, not a
free-word identity.

## Requested gate audit

`PASS` in the norm/key row below means the explicitly stated local word or
artifact fact only.  It does not mean that the lane has the corresponding
PB4 or global theorem.  `WRONG-SCOPE` means that an adjacent computation is
present but is not the requested typed object.

| gate | 5/141 AutomaticStructure | 61/100 Tietze | exact reason/anchor |
|---|---|---|---|
| F6/158 **bidirectional** Tietze | **MISSING** | **MISSING** | 5/141 uses opaque `IsomorphismSimplifiedFpGroup` (`search/d972_b4_u_simplified_transport_v1.g:145-160`) with `D972STCheckMaps=false` by default (`:161-166`); 61/100 has independent elementary replay, but the `new_to_old` ledger is not an inverse free-word composition certificate (`crosscheck/check_d972_b4_norm_tietze_dense_v1.py:362-450,595-637`). |
| rho/coface/marked F2 | **WRONG-SCOPE** | **WRONG-SCOPE** | Both replay the canonical F2-to-F6 word map and rho orbit, but neither consumes A.18 coface images or a marked PB3 kernel receipt. The transport input/norm binding is only `:111-139`; the automatic lane only checks the transported 5/141 receipt (`search/d972_b4_simplified_automatic_v1.g:61-75`). |
| rho^5 | **MISSING** | **MISSING** | Both use five factors but do not check rho^5 in K(0,5). The K05 source itself says this is deferred (`stage2_k05.g:90-109`); the stronger exact K05 check exists only in the separate universal driver (`search/d972_b4_universal_v2.g:102-129`) and is not bound into either lane receipt. |
| 28x5+18 component provenance | **MISSING** | **MISSING** | The new checker proves only the 158-row layout `18+5*28`; the lane receipts pin an opaque 158 list and contain no proof that the prefix is the K05 relator family and the 28 seeds are the current marked Q0/M relators. The universal construction that would provide this meaning is separate (`universal_v2.g:143-162`). |
| norm product order | **PASS (word-level)** | **PASS (word-level)** | Both use the exact reverse orbit `rho^4 rho^3 rho^2 rho rho^0` (`u_simplified_transport_v1.g:90-100`; independent v4 base checker `check_d972_b4_norm_tietze_dense_v1.py:133-152`). This is not by itself the paper's actual `D-tilde`/pentagon bridge; `docs/notes/b4_direct_adjudication_feasibility_v1_2.md:153-171` distinguishes that bridge. |
| 972 keys / 486 duplicate map | **PASS (artifact binding only)** | **PASS (artifact binding only)** | The independent static checker verifies source/artifact row binding, 972 unique target keys, and 486 exact F2 pairs; the canonical pins are source `c61b2b...`, word artifact `564a921b...`, target `9c77e676...`, norm `ecf0cc84...`. This is not a typed all-fiber or cofinal enumeration. |
| M typing | **MISSING** | **MISSING** | No finite-index normal PB4 kernel, induced PB3 equality, or named `M=K^(9)∩N_S4` bridge is carried by either receipt. The current semantic audit explicitly keeps this UNKNOWN (`sol/luna_reply_152_b4_semantic_bridge.md:233-240`; `sol/luna_reply_152_b4_a_terminal_bridge.md:112-137`). |
| B4/S4 core | **MISSING** | **MISSING** | The finite Q0/calibration component is not a B4/S4 normal-core certificate; neither lane contains a core construction or B4-stability proof. |
| settled / onto | **MISSING** | **MISSING** | The historical finite worker checks literal equations, surjectivity, and computes `settled` (`search/d972_dovetail_worker_v1.g:461-490`), but appends rows without filtering on `settled` and only exports the key-set count (`:496-510`). Neither 5/141 nor v4 carries a complete settled/onto ledger. |
| arithmetic / outside label | **MISSING** | **MISSING** | Neither receipt has arithmetic/genuine/Ihara labels or an outside-row proof. A 972 finite calibration count is not the Corollary 5.4 all-refinements statement (`docs/week1-定義ノート.md:173-179`). |

## What is actually established

The canonical JSON/artifact facts are independently reproducible:

* 158 signed F6 relators and the current sphere-derived rho list are pinned;
* the 972 F2 roof rows match the artifact row-for-row;
* the exact word norm has the stated reverse-orbit order and digest;
* target keys are unique, with a complete 486-pair exact-F2 duplicate map.

The 61/100 lane additionally has a genuine one-way fixed-basis replay: the
v4 wrapper pins 100 events and final dense width 61
(`search/d972_b4_norm_tietze_trace_v4.py:19-31,66-90`), and its v3 checker
delegates to the independent elementary replay
(`crosscheck/check_d972_b4_norm_tietze_dense_v3.py:61-100`).  This is a
lossless local presentation trace, not a bidirectional F6/Tietze proof of the
PB4 meaning and not a finite quotient result.

The 5/141 lane has a valid local shape gate and exact norm substitution, but
its two GAP maps are not independently relator-replayed in the normal path;
the Python checker only verifies substitution of all 972 norms
(`search/check_d972_b4_u_simplified_transport_v1.py:136-178`).  Its
AutomaticStructure receipt, if/when run 31952681960 finishes, therefore can
only be evaluated after the missing typed gates above are considered.

No workflow was changed, no dispatch/commit/push was performed, and the four
previous v4 SHA-repair files were left intact.
