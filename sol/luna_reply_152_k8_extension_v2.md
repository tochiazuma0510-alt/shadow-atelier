# Luna reply 152 — D972 k=8 compressed extension route v2

Date: 2026-08-17. This is a design/preflight delivery only. No local GAP,
workflow edit, commit, push, or dispatch was performed.

## Result

The PSL(2,8) factor can be removed from the extension-class search: every
outer action \(P\to\operatorname{Out}(H)\) is trivial, and the central
\(P\)-obstruction is zero. Thus a \(Q_0=G_9\times P\) extension is a G9-side
extension times a split centralizing P-section. The new harness enumerates the
five order-eight kernels and the marked Hom(G9,Out(H)) orbit cells, then
accepts a concrete typed extension cell for the existing exact 972-fibre
worker. It does not claim that the remaining G9-side nonabelian extension
classes have already been enumerated.

## Files

* search/d972_k8_extension_v2.g — GHA-only preflight and one-cell bridge.
  preflight builds G9 and PSL(2,8), checks the Schur-cover gate, constructs all
  five order-eight groups, enumerates marked outer-action pairs/orbits, and
  runs the C2 H² lane through cohomolo when available. bridge reads one
  classifier-produced D972_TASK cell and calls only the frozen shadow-fiber
  stage.
* search/check_d972_k8_extension_v2.py — independent Python checker for the
  source/target binding, group tables and automorphism counts, preflight
  contract, reduction contract, and the exact 972/isolated/settled/outside
  terminal gate.

The old v1 files are unchanged.

## P-side reduction theorem

Let \(1\to H\to E\to Q_0\to1\), with \(Q_0=G_9\times P\) and
\(P=\mathrm{PSL}(2,8)\). The five order-eight kernels have

\[
\begin{array}{c|ccccc}
H&C_8&C_4\times C_2&C_2^3&D_8&Q_8\\ \hline
|\operatorname{Out}(H)|&4&8&168&2&6.
\end{array}
\]

These values are all \(<|P|=504\). Since P is simple, a nontrivial map
\(P\to\operatorname{Out}(H)\) would be injective, which is impossible.
Therefore the P outer action is trivial in every five cases.

For a lift e of p, triviality of the outer action lets us multiply e by an
element of H so that it centralizes H. Consequently \(C_E(H)\to P\) is onto
and has kernel \(Z(H)\). The resulting central extension is classified by
\(H^2(P,Z(H))\). The exact GAP Schur APIs used by the preflight are
AbelianInvariantsMultiplier(P) and EpimorphismSchurCover(P); the required
result is

\[
M(P)=1,\qquad P^{\rm ab}=1,\qquad H^2(P,A)=0
\]

for every abelian coefficient group A, by the universal-coefficient sequence.
In particular the full 2-primary part is zero, not merely its odd part. The
primary API documentation is GAP's lib/schur.gd; the standard group record
for PSL(2,8) also records trivial Schur multiplier:
https://gap-system.github.io/gap/doc/ref/chap47.html
https://www.lmfdb.org/Groups/Abstract/504.156

Hence the central extension splits, giving \(S\cong P\le C_E(H)\). For a lift
of \(a\in G_9\), its commutator with S lies in \(Z(H)\) and is a homomorphism
\(P\to Z(H)\); P is perfect, so this homomorphism is zero. Thus S centralizes
the whole G9-side lift and \(E\cong E_{G_9}\times S\).

This is the reduction used by v2. It is a reduction of extension
classification, not a B4 absorption theorem.

## Correct finite universe and a v1 defect repaired

The complete SmallGroups(8) universe is still
\(C_8,C_4\times C_2,C_2^3,D_8,Q_8\). The GAP IDs are

\[
 C_8=[8,1],\quad C_4\times C_2=[8,2],\quad
 C_2^3=[8,5],\quad D_8=[8,3],\quad Q_8=[8,4].
\]

The v1 GAP adapter used the user-facing order as if it were the GAP ID order;
that sends the C2^3 label to ID 3 and D8 to ID 4. The v2 adapter explicitly
uses [1,2,5,3,4] and retains the requested user-facing order. This was found
by static inspection; no local GAP run was used to turn it into a result
claim.

The v2 table/aut checks are independent of GAP's AutomorphismGroup: they
rebuild multiplication tables and brute-force all 7! identity-fixing
permutations. Expected automorphism counts are
\(|\operatorname{Aut}(H)|=(4,8,168,8,24)\), and table SHA-256 values are pinned
in both the GAP and Python files.

## G9-side cells and characteristic reductions

The preflight reconstructs MakeGn(9) and checks \(|G_9|=2916\). For each H it
constructs Out(H) as Aut(H)/Inn(H) without NormalSubgroups or
IsomorphismGroups, enumerates every pair of images of the marked G9
generators accepted by GroupHomomorphismByImages, and quotients these pairs by
conjugation in Out(H). The output records all raw Hom pairs and orbit
representatives.

There is also a useful typed tower reduction. Each H has a proper subgroup J
that is characteristic, or is proved invariant for the actual G9 action:

\[
\begin{array}{c|c|c}
H&J&H/J\\ \hline
C_8&C_4&C_2\\
C_4\times C_2&2H\simeq C_2&C_2^2\\
C_2^3&\text{a G9-invariant line }C_2&C_2^2\\
D_8&Z(H)\simeq C_2&C_2^2\\
Q_8&Z(H)\simeq C_2&C_2^2.
\end{array}
\]

For C2^3, the action is a subgroup of GL3(2). The v2 GAP lane checks every
enumerated G9 action for a fixed nonzero vector, rather than assuming every
GL3(2) subgroup is reducible. There is also a short order canary: the image
order divides gcd(|GL3(2)|,|G9|)=gcd(168,2916)=12. For every group of order
dividing 12, either there is a nontrivial normal 2-subgroup or there is a
normal C3; at order 12 the exceptional classification case A4 has normal
V4. The C3-fixed line is invariant. In characteristic 2 a nontrivial normal
2-group has nonzero fixed space, so faithfulness plus irreducibility is
impossible in that case as well. Thus every faithful image arising from G9
has a proper invariant subspace; the emitted receipt still passes the
exhaustive invariant-line
check, and otherwise the tower reduction is rejected.

This makes k=8 a refinement of the already audited order-2/order-4 quotient
types, but it does not by itself classify all lifts of a quotient extension.
For abelian H, the remaining cells are \(H^2(G_9,H_\alpha)\). For D8 and Q8,
an outer action must first pass the abstract-kernel obstruction; after a lift
to Aut(H), the extension set is nonabelian H² data. The v2 report therefore
does not replace these by an unjustified linear H² call.

The current script enumerates the exact \(H^2(G_9,C_2)\) classes (the common
characteristic central layer) with CHR/cohomolo when that package loads. It
does not call a pcp cohomology routine on Q0: the non-solvable P factor has
already been removed by the split-centralizing argument above. If the G9
package is absent or exceeds the explicit class cap, the receipt says
UNAVAILABLE; it is never read as an empty class set. Full H8 typed-tower
classification remains the next implementation stage.

## 972 reduction-fibre and outside gate

The bridge accepts one classifier-produced concrete extension cell encoded as
a raw D972_TASK; this is a representation of one already-classified cell, not
a loop over \(\operatorname{Aut}(H)^2\times H^{158}\times H^2\). It delegates
the accepted cell to the frozen worker's literal B3 equations and requires
its exact 972 target binding. The bridge additionally requires the cell to
supply K8E_OUTSIDE_LABEL and K8E_OUTSIDE_NON_ARITHMETIC=true from the
external outside ledger.

The independent Python checker accepts a fibre envelope only if all of:
target count and target-key count 972, digest
9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62; exact
fibre vector, isolatedness, and all-shadows-settled; an outside label marked
non-arithmetic and sourced from the external ledger; and producer/checker
agreement plus a final postcheck seal for a terminal claim.

Only a sealed zero fibre becomes A_TERMINAL_ELIGIBLE. A completed nonzero
fibre, timeout, missing H² lane, or finite all-pass result is UNKNOWN and is
not B evidence.

## Quote-safe GHA recipes (not dispatched)

Preflight:

    gh workflow run gap-run.yml --ref <commit-sha> -f script=search/d972_k8_extension_v2.g -f preamble='K8E_MODE:="preflight";;K8E_OUTPUT:="ci/out/d972_k8_extension_preflight.json";;' -f out_dir=ci/out -f timeout_min=60 -f with_pquot_packages=true

One classifier-produced compressed cell:

    gh workflow run gap-run.yml --ref <commit-sha> -f script=search/d972_k8_extension_v2.g -f preamble='K8E_MODE:="bridge";;K8E_CELL_G:="search/certs/d972_k8_cell_0000.g";;K8E_OUTPUT:="ci/out/d972_k8_cell_0000.json";;' -f out_dir=ci/out -f timeout_min=240 -f with_pquot_packages=true

These are recipes only. The cell path must be bound to a classifier receipt and
an external outside label before dispatch; no such dispatch was made.

Expected operational envelope (not measured locally): preflight is a single
GHA process with an expected 10–60 minute range and 8 GiB RAM safer minimum;
one accepted bridge cell reuses the finite presentation/MTC and 972 scan and
should be budgeted 60–240 minutes with 8–16 GiB RAM. These are timeout and
provisioning recommendations, not completion claims.

## Static checks performed

    python -B -m py_compile search/check_d972_k8_extension_v2.py
    python -B search/check_d972_k8_extension_v2.py --self-test
    K8_EXTENSION_V2_STATIC_SELFTEST_PASS groups=5 k=8 relators=158 targets=972
    git diff --check -- search/check_d972_k8_extension_v2.py search/d972_k8_extension_v2.g

Current file hashes:

    search/check_d972_k8_extension_v2.py
    EB37981490074C86B0C78B357713EBF31AF19C7E32B7DBABEEBEC94903C7FD66
    search/d972_k8_extension_v2.g
    C8C5F38D1798216C22B788B7868CA4B0FA79A0DB16195E6D637DF3AC816EB44E

Final status:

    K8_P_OUTER_ACTION_TRIVIAL_BY_SIMPLE_ORDER;
    K8_P_MULTIPLIER_AND_2_PRIMARY_OBSTRUCTION_REQUIRED_ZERO;
    K8_COMPLETE_FIVE_GROUP_UNIVERSE_WITH_CORRECT_SMALLGROUP_IDS;
    K8_HOM_OUTER_ORBITS_GHA_PREFLIGHT;
    K8_H2_C2_ENUMERATION_GHA_ONLY_FAIL_CLOSED;
    K8_FULL_H8_TYPED_TOWER_NOT_YET_ENUMERATED;
    K8_EXACT_972_ISOLATION_SETTLEMENT_OUTSIDE_GATE;
    K8_ZERO_FIBRE_ONLY_A_TERMINAL;
    K8_FINITE_ALLPASS_NOT_B;
    K8_NO_LOCAL_GAP;
    K8_NO_WORKFLOW_NO_COMMIT_NO_PUSH_NO_DISPATCH;
