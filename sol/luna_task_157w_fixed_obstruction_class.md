# Luna task 157w - can the A.18 obstruction class be proved self-fixed?

Role: independent mathematical auditor/co-designer. No GAP, implementation,
git, or GHA.

Allowed write only:

- `sol/luna_reply_157w_fixed_obstruction_class.md`

Read replies 152 joint-cocycle/chief-obstruction and 157o/q/s/t. The CRT and
arithmetic-reset improvements become much stronger if, for every finite-stage
shadow y, its own full lifting obstruction class is fixed by the action induced
by y.

Audit whether this fixedness can be proved from general obstruction theory
with less work than constructing a full contracting homotopy.

1. For an equivariant crossed 1-cocycle `b(g)` valued in an arbitrary cokernel,
   determine whether `g*b(g)=b(g)` follows (it appears not to). Give the
   smallest countermodel if false.
2. If the true obstruction lives in a group/operad cohomology `H^2`, inner
   automorphisms often act trivially on cohomology. State and prove the exact
   theorem, and decide whether the shadow y action here is genuinely inner on
   the required *typed PaB deformation complex* rather than merely an external
   coefficient action.
3. Determine the minimum data needed to define that class and prove fixedness:
   actual A.13-A.15 relations, A.18 cofaces, syzygies/d2, gauge/correction
   quotient, marking/onto/charming cells. Distinguish fixedness from vanishing;
   no contracting homotopy is requested.
4. Check whether Wells-style invariance of an extension class, naturality of a
   lift obstruction under its centralizer, or a mapping-space obstruction
   theorem supplies the needed fixedness without assuming the conclusion.
5. State the exact impact on the CRT safety game if fixedness is proved, and
   what remains for p=2,3 and nonabelian chiefs.

Use primary/local sources with exact pins where possible. Return a theorem,
counterexample, or conditional lemma; do not claim B4-B.
