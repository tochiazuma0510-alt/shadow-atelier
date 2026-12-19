# Sol(max) reply 535 -- independent seed1 central-C3 finite audit

## Verdict

`SEED1_CENTRAL_C3_AUDIT_PASS`

All five finite claims replay from the pinned raw tables.  The resulting Fox
norm argument is sound over `F3`, and conjugators whose marked images differ
by a power of `s` give the same column already before occurrence transport or
physical quotienting.  These are cross-checked finite facts plus a paper
algebra consequence; none is promoted to Lean-verified status.

## F1. Pins and independent reconstruction method

Fresh byte reads gave the two commissioned receipt identities exactly:

| input | bytes | SHA-256 |
|---|---:|---|
| task157ee joint receipt | 2,166,036 | `1c3ad7a7124cee152eb40968cf212c14641a9f8720063c85f70533864898d0df` |
| task157ee q3 chief receipt | 231,570 | `3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72` |

The other frozen sources read in full were:

| source | bytes | SHA-256 |
|---|---:|---|
| compact owner v1 | 68,222 | `be17be107103a218123cd0e1eb8455377ca2b52a2e54ec629f3744ad4c2d32f9` |
| q3 checker v1 | 89,082 | `ddb52ddae18327209692f0f6eb8b4f65cbdd446155be660a621de24274cc3f73` |
| proof v397 | 10,452 | `806c0e7015866edc917a9c07c8a3c340a6a5a29c75b751f25b91b534155936b2` |
| proof v405 | 8,727 | `c244203e1694330015a3d03172fa6a32678f0761ff73e5ee11ddc1cf8d3d926a` |

I used a short inline `python -B -` reader, without importing either producer
or checker.  It authenticated the raw and decoded hashes of the packed
`u16-le` transition/parent arrays, rebuilt each of the 243 parent-section
words, and checked that every section walks from identity to its stated
target.  Multiplication of states was then performed only by those section
words and the `243 x 26` transition table.  The chain audit enumerated only
this 243-element table.  The PB3 audit used a separately written positive-PC
rewriter on its four-generator relation table and evaluated only the words
and elements at issue.  No conclusion/status flag was consulted.

## F2. Gamma chain and centrality -- PASS

With identity numbered `0` and the same zero-based state numbering used by
the compact owner, ascending-state selection of the first element extending
the preceding subgroup to a normal index-three step gives

```text
PC states:     [1, 30, 12, 60, 3]
prefix orders: [1, 3, 9, 27, 81, 243]
```

Each preceding prefix was checked normal in the next.  For the first state
`s=1`, direct table multiplication gives

```text
s != 0,  s^2 != 0,  s^3 = 0,
s*a = a*s for every one of the five selected PC states,
s*g = g*s for all 243 Gamma states.
```

Thus `s` has exact order three and is central in Gamma.  Its reconstructed
section is the singleton zero-based record slot `[0]`, i.e. correction-fibre
record 1.

The four raw action rows belonging to record 1 are

```text
[1,1, 1,2,1,0,0,0,0]   [1,1,-1,2,1,0,0,0,0]
[1,2, 1,2,1,0,0,0,0]   [1,2,-1,2,1,0,0,0,0].
```

Here the second field selects `x` or `y`, the third selects the stored
`g^-1*r*g` or `g*r*g^-1` orientation, and the endpoint field is one-based.
All four endpoints are therefore state `2-1=1`.  Hence both conjugation
orientations for both marked generators fix `s`.  Since Gamma together with
`x,y` generates the marked Delta0 extension, `s` is central in that full
extension, not merely in Gamma.

## F3. Literal word and compact relator 1 -- PASS

Let `v` be correction-fibre record 2 and `w` record 1.  Direct free-word
inspection gives

```text
len(v) = 34,       exp(v) = (12,0),
len(w) = 68,       exp(w) = (24,0),
w = v concatenated with v literally.
```

Both words are freely reduced; the join has last/first letters `2,1`, so the
square creates no cancellation.  As the section of `s` is exactly record 1,
its chosen source is literally `w`.  The first internal PC power relation is
the source for `s^3` followed by the inverse collected source for its target.
The target is identity, whose collected source is empty.  Consequently the
first compact relator is literally the freely reduced concatenation

```text
w w w,  length 204,  exponent pair (72,0).
```

This reconstructs the relator from the table and the v397 Theorem 1.1
power-relation recipe; it does not copy a compact-owner output field.

## F4. Independent PB3 PC replay -- PASS

The raw PB3 receipt has four PC generators, relative orders
`[3,3,3,3]`, identity power rows, six positive-conjugate rows, and six
inverse-conjugate rows.  The independent collector replayed all twelve
conjugation entries and all four inverse entries.  Evaluating correction
words with the frozen marked associator pair

```text
x -> a12 = (1,0,0,0),   y -> a23 = (0,0,1,0)
```

gave, rather than copied,

```text
record 1 -> (0,0,0,1),
record 2 -> (0,0,0,2).
```

Put `e4=(0,0,0,1)`.  It is a nonidentity normal form, `e4^3=1`, and direct
multiplication with each of the four PC generators commutes.  It is therefore
central of exact order three.  Also the marked braid-centre product replays as

```text
z3 = a12*a13*a23 = (1,1,1,0),
<e4> = {0000, 0001, 0002},
<z3> = {0000, 1110, 2222}.
```

Direct multiplication also confirms that `z3` commutes with every PC
generator.  The displayed cyclic subgroups intersect only in identity, so
the record-1 central C3 is independent of the braid-centre C3.  (The fourth
coordinate in `z3^2=2222` is the collected commutator contribution, not a
failure of independence.)

## F5. Fox norm consequence -- SOUND AT PAPER LEVEL

For the left-prefix convention,

```text
J(uv) = J(u) + rho(u) J(v).
```

Since `rho(w)=s` and `s^3=1`, iteration gives

```text
J(w^3) = (1+s+s^2) J(w).
```

Over `F3`,

```text
(s-1)^2 = s^2-2s+1 = 1+s+s^2,
```

so this is exactly the asserted `(s-1)^2 J(w)` norm column.  For the
conjugation convention `delta*w^3*delta^-1`, the product rule and
`rho(w^3)=1` cancel the two derivatives of `delta`:

```text
J(delta*w^3*delta^-1) = rho(delta) J(w^3).
```

If another conjugator has marked image `rho(delta)s^a`, then
`s^a(1+s+s^2)=1+s+s^2`; if the power occurs on the other side, centrality of
`s` moves it to this position.  The two columns are therefore identical in
the source module itself.  Any well-defined equivariant occurrence map and
subsequent physical quotient/aggregation preserves that equality.

There is a terminology detail worth making explicit: v405 keeps eleven
separately tagged correction occurrences (six PB3 plus five PB4) before
physical aggregation, while the surrounding construction has seven
contexts/eliminated boundary closures.  The conclusion is unchanged under
either intended reading of `seven-occurrence`, because equality holds before
either layer.

## Claim boundary

The finite assertions above retain cross-checked status through the frozen
producer/checker receipts plus this non-importing bounded replay.  The Fox
calculation is an audited paper consequence and remains `verified=false`.
It supplies a central-C3 seed redundancy only; it does not establish an A0
solution, COMMON word, compatible lift, NONMEMBER result, fake witness, or
Ihara witness.  All of those flags remain false.

No code, workflow, artifact, claim ledger, or file other than this designated
reply was changed, and no large closure/search was run.

`SEED1_CENTRAL_C3_AUDIT_PASS`
