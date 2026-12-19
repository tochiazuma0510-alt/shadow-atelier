# Task 585 — independent audit of explicit normalized-kernel words (v459)

## Verdict

`PASS`

The v459 argument is mathematically sound on its stated finite premises. No
repair is required. This is a candidate-paper audit only; `verified=false`
remains in force because no Lean proof is supplied.

## F1. Independent word reconstruction

I rebuilt the nineteen words from the pinned `P_RELATORS`, `G9_RELATORS`,
and `SPLIT_WORDS`, using an independent free reducer and the specified compact
ASCII JSON serialization. The roster has 19 words and the resulting digest is
`dcb8ce42c8324b0ce2a5018007f3d664da5568ee73182758a9f358deba84bc2a`, matching
the pinned digest and the JSON roster exactly. Direct marked-permutation
evaluation gives the identity for all 19 words under each of the five
registered substitutions; in particular every `q_j` is in `Omega_0`.

For the prescribed products I obtain:

| word | reduced length | exponent | compact-JSON SHA-256 |
|---|---:|---|---|
| `r_x=q_1 q_6^(-2) q_7^4 q_9` | 1058 | `(2,0)` | `82fa1ff07d5269e5228fb411b97321b61869791c49133aaa65161f44d16b6f2c` |
| `r_y=q_8^(-1) q_4^(-1)` | 466 | `(0,2)` | `88657577db0338fd5c58f7edeec205c27ce5ff5ddba128b8af403167cb232ac0` |
| `c_x=r_x^9` | 9522 | `(18,0)` | `2935d479d5896360e71b66aa95bcb964cdb04d9716f27c06f492034b5ac98abb` |
| `c_y=r_y^9` | 4194 | `(0,18)` | `c1f3ebec1ef6c448b854b216f8473e674a67a3b5d3a3059888af016293a1a6dd` |

The exponent arithmetic independently checks

`(0,-40)-2(0,-12)+4(-4,-32)+(18,144)=(2,0)` and
`-(0,-54)-(0,52)=(0,2)`.

## F2. Group inclusions and literal ninth powers

The marked Q0 source has order 1,469,664; the cited rung quotient has order
54,432 and is a quotient of Q0, hence `Omega_0 subset Omega_2`. The Delta/Gamma
computation records `|Gamma|=243` and `Exp(Gamma)=9` (the latter is also the
`Gamma_exponent=9` line of `a0_paper_delta_v2_output.txt`). Since each `q_j` is
in `Omega_0`, both `r_x,r_y` map under `Theta` into `Gamma`. Therefore their
literal ninth powers, not just abelianized classes, satisfy

`Theta(r_x^9)=Theta(r_y^9)=1`,

so `c_x,c_y` are literally in `Omega`. No Smith/preimage or normal-closure
lifting assumption is being substituted for this equality.

## F3. Homology, J, and conventions

Because `r_i` is in `Omega_0 subset Omega_2`, in
`H_1(Omega_2; F_3)` one has `[r_i^9]=9[r_i]=0`. The `J` used by v457/v458 is
the inclusion-induced first-homology map from `Omega` to `Omega_2`; this is the
zero/nonzero invariant relevant here. The addendum's left-prefix Fox rows and
marked Cayley orientation choose coordinates for that map, but changing to the
opposite Fox convention only changes the coordinate presentation, not the
kernel or the asserted zero classes. The conjugation action is immaterial to
the power argument; no characteristic-3 averaging is used. Thus `J(c_x)=J(c_y)=0`.

## F4. Normalization and dimensions

The ordinary exponent map gives

`nu(c_x)=(18,0)/18=(1,0)=e_x` and
`nu(c_y)=(0,18)/18=(0,1)=e_y` in `F_3^2`.

These two values lie in `nu(ker J)` and span `F_3^2`, so `e_2=2` without
assuming that `nu`'s rank alone is enough. Substitution into v457 gives

`dim(K_2)=54,428`, `dim(hat K_2)=54,430`, `dim(S_2)=54,428`,

exactly five legality/transgression rows, and total grade-2-through-6 cap
deficit `5-e_2=3` (with the stated grade-two lower bound 12,092). The v457
short exact-sequence bookkeeping is consistent with these values.

## F5. Boundary

The two words `c_x,c_y` are genuine literal adjustment/normalization witnesses missing
from v458. They do not provide a physical fibre solution, an A0 decision, a
COMMON/compatible lift, a fake/Ihara witness, or Lean verification; those gates
remain open exactly as v459 states.

`verified=false`

## Reproducibility receipt

- audited proof: 5,334 bytes, SHA-256 `9550faa47544952d12eac89fe61ccc46ccb155f105043b86724443abb9fa95e7`
- reply file: `4,033` bytes total; SHA-256 below is over the UTF-8 audit body before this receipt block: `704f6258ba7e39491c4303383c3983b341a2755f159180cd372bb9110581d244`
