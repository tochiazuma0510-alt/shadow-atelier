# Luna reply 152 — N_S4 Lochak–Schneps convention correction (v2)

**v2 supersedes the numerical conclusion in `luna_reply_152_ls_ns4_independent_v1.md`.** The v1 `48` failures were a convention canary, not a mathematical obstruction.

## Correct convention

The repository definition note, W-1/W-2/W-4, fixes

```text
paper word AB  <->  GAP native product B*A
paper_mul(a,b) := native_mul(b,a)
```

Consequently, with the certificate word evaluator (prepend), paper

```text
tau(y) = y^-1*x^-1
```

is natively `X^-1*Y^-1`, not `Y^-1*X^-1`. The equation products must also use `paper_mul`:

```text
f = paper_mul(theta(g)^-1, g)
paper f*x^m = paper_mul(f, X^m)
paper tau(h)^-1*h = paper_mul(tau(h)^-1, h)
paper tau(h)^-1*x*y*h = paper_prod(tau(h)^-1, X, Y, h)
```

The noncommutative reversal canary passes: `native_mul(X,Y) != native_mul(Y,X)` and `paper_mul(X,Y) == native_mul(Y,X)`.

## Reaudit

`search/check_ls_ns4_independent_v2.py` reconstructs the marked (G=PSL(2,8)) quotient (order 504, (X)-order 9), replays all 54 exact `(m,f_word)` rows, and scans all 504 (g,h) values for both Corollary 1.8 equations. It also runs two negative controls side-by-side.

| replay | first equation | second equation | both | failures |
|---|---:|---:|---:|---:|
| **correct paper convention** | 54/54 | 54/54 | **54/54** | **0** |
| native products, corrected tau generator | 54/54 | 7/54 | 7/54 | 47 |
| exact v1 legacy (native products + reversed tau) | 54/54 | 6/54 | 6/54 | 48 |

For the correct paper replay, every row has 8 first-equation solutions and 9 second-equation solutions. Thus the previous 48-failure pattern is exactly the negative-control signature of the convention error.

## Consequence for the shortcut

All 54 (N_{S4}) shadows pass the Lochak–Schneps necessary equations under the pinned paper convention. Therefore this factor supplies **no LS obstruction** to any of the 54 rows, and there is no valid transport of LS failures to the 648 outside roof cells. This route is negative as a fake-shadow shortcut. Passing the necessary equations does not prove that the rows are arithmetic or genuine; it only removes this obstruction.

The earlier v1 reply remains versioned for audit history and must not be used as a mathematical verdict.

## Reproduction and digests

```text
python search/check_ls_ns4_independent_v2.py
```

```text
search/check_ls_ns4_independent_v2.py                427db8c71c841c15ef05b2f1ac7a43ca2f3a63e8a13df09b94d8c68986e0cac6
certificates/S4.v2.json                              c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d
search/certs/s4_settled54_v2_20260812.json           6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38
canonical 54-row projection                         78bc91fbcab048bab474eaf284f5ab04478eddf5ecfb94dac927258b60cca176
papers/2405.11725-nonabelian-quotients-gt-elementary.pdf
                                                       dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3
```

Grade: independent finite replay / convention audit; not Lean verified.
