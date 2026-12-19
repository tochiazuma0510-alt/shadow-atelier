# Exact q3 correction-fibre retargeting v85

Author: Sol / 2026-08-26

Status: paper proof.  The finite 27-element kernel used in the application
is cross-checked in the 157da/157dk q3 receipt.  Whether the retargeted
616-letter R07 branch contains a successful relative-Frattini correction is
currently being computed.  `verified=false`; no cofinal lift or witness is
declared.

## 1. Fibre translation lemma

Let

\[
 1\longrightarrow K\longrightarrow E_3
   \xrightarrow{\pi}Q_0\longrightarrow1
\tag{1.1}
\]

be the frozen finite source extension.  Let \(g_0,g_1\in E_3\) have the
same complete coarse value:

\[
 \pi(g_0)=\pi(g_1)=q.
\tag{1.2}
\]

### Lemma 1.1 (BASE-INDEPENDENT COMPLETE FIBRE)

There is a unique

\[
 k_{01}=g_0^{-1}g_1\in K
\tag{1.3}
\]

such that \(g_1=g_0k_{01}\).  Consequently

\[
 \boxed{g_0K=g_1K=\pi^{-1}(q).}
\tag{1.4}
\]

Since \(K\lhd E_3\), the same set is also

\[
 Kg_0=Kg_1=\pi^{-1}(q).
\tag{1.5}
\]

Thus an exact enumeration of all elements of \(K\) gives the complete
fine source fibre above \(q\) for every chosen base word above \(q\).

#### Proof

Equation (1.2) gives

\[
 \pi(g_0^{-1}g_1)=q^{-1}q=1,
\]

so (1.3) lies in \(K\); uniqueness is immediate.  Right multiplication
by \(k_{01}\) permutes \(K\), proving (1.4).  A kernel is normal, giving
(1.5). \(\square\)

### Corollary 1.2 (LOSSLESS REINDEXING)

If \((k_i)_{i=0}^{|K|-1}\) is a fixed ordered enumeration of \(K\), the
candidate lists \((g_0k_i)_i\) and \((g_1k_i)_i\) differ by a permutation
whose index map is right multiplication by \(k_{01}\) in \(K\).  If
explicit word representatives and a finite collector are supplied, this
permutation is computed exactly and requires no new search.

This corollary concerns only the source fibre.  It does not transport any
relation verdict.

## 2. Why old coface success cannot be inherited

Let \(\phi_j:E_3\to E_4\) be the five ordered A.18 cofaces.  For a fixed
multiplication convention the fine candidates are

\[
 f_i=gk_i,
\tag{2.1}
\]

but their coface values are

\[
 \phi_j(f_i)=\phi_j(g)\phi_j(k_i).
\tag{2.2}
\]

Replacing \(g_0\) by \(g_1=g_0k_{01}\) changes every row of (2.2) by the
specific factor \(\phi_j(k_{01})\).  Unless the lossless reindexing is
proved simultaneously in all five coface coordinates and in both
hexagons, the old pass index has no meaning for the new base.

In particular,

\[
 \pi(g_0)=\pi(g_1)
\quad\not\Longrightarrow\quad
 \phi_j(g_0)=\phi_j(g_1).
\tag{2.3}
\]

Equality of a row number, a G9 key, or a PSL coordinate proves only the
left side of (2.3).  A valid retarget therefore reuses the **complete
candidate universe** but recomputes, for the new literal word, all of:

1. the two hexagons;
2. the printed-order five-coface A.18 word;
3. the relative-Frattini boundary membership;
4. charmingness and the exact marked value;
5. all required onto/settlement maps.

### Proposition 2.1 (SAFE RETARGET RULE)

Suppose the following are certified:

1. (1.1) is exact and \(K\) has been completely enumerated;
2. the new literal base word has the same complete \(Q_0\)-value as the
   old base;
3. every candidate in (1.4) is represented by one word on the registered
   multiplication side;
4. every gate in the preceding list is directly replayed for every new
   candidate.

Then the retargeted scan is exhaustive for that exact finite source fibre.
A positive candidate is a literal one-edge successor.  If the target
transition quotient and boundary membership are also complete, an empty
scan is an obstruction for that fixed finite prefix; otherwise it is
`UNKNOWN`.

#### Proof

Lemma 1.1 proves that no source lift above \(q\) lies outside the list.
Conditions 3--4 make the relation predicate a directly evaluated predicate
on each element of that complete list.  The positive and negative
conclusions follow, with the stated target-completeness qualification.
\(\square\)

## 3. Frozen q3 application boundary

The 157da/157dk computation proves, with producer/checker agreement, that
the relevant **coarse q3 source projection** kernel has exactly 27 elements
and exports one word representative for each.  Therefore, once complete
coarse-value equality is replayed, those 27 values may be retargeted to the
616-letter finite R07 branch without enlarging that coarse source search.
They are not the next relative-Frattini correction quotient
(J_H/J_\Phi).

Preliminary retargeting has already found that the old 20-letter base and
the 616-letter base agree in their coarse PSL/G9 coordinates but disagree
in the old fine E3 coordinate and in all five old E4 coface coordinates.
This observation is not yet a final computation receipt.  Its mathematical
effect is nevertheless fixed by Section 2: the old positive verdict cannot
be inherited, while a fresh complete 27-point scan remains valid after its
coarse equality and word representatives are independently checked.  Such
a scan only chooses/reindexes the coarse q3 base.  It cannot certify an
empty next-edge fibre.

The existing relative-Frattini v9/v10 run `32261068150` searched a
registered 4096-word dictionary.  All 4096 candidates failed its first
membership target, but the producer and checker correctly labelled the
outcome `B345_RELFRAT3_WORDEXPR_SEARCH_INCOMPLETE` and
`unknown_not_obstruction`; `full_universe_claimed=false`.  Retargeting that
dictionary to the 616-letter branch is likewise only a positive
semidecision unless a separate finite presentation computes the whole
(J_H/J_\Phi).

The result of that scan will be one finite branch edge.  Even a positive
relative-Frattini receipt will not identify the 616-letter word with the
abstract profinite \(F_{07}^{\mathcal C}\), and it will not prove a
cofinal all-stage selector by itself.
