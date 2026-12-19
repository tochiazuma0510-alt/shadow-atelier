#!/usr/bin/env python3
"""PILOT-2 ben3 / CAL -- step A: forensics on the PRINTED KMSV Example 5.27 data.

spec = scratchpad/pilot2_spec_v1.md v1.1 (sha16 1ff1b9713d2d9207), sec.5 G-5-CAL.
ruling 1802 (ben3 dispatch).

Everything here is EXACT arithmetic in Q(nu), nu = (-1+sqrt(-7))/2, nu^2 + nu + 2 = 0.
No numerics, no reference to our own computation.  The purpose is to decide the
PRE-REGISTERED quarantine question (spec sec.5 "printed-value quarantine rule":
"p_1 is missing its y^5 term and its constant term; p_2 is missing its constant term
 -- possible typo / transcription loss") BEFORE any expensive layer is run.

SOURCE OF THE PRINTED VALUES:  papers/kmsv-1311.2081-numerical-belyi-maps.pdf,
pages 50 (quartic, the three special points) and 52 (p_2, p_1, p_0), read from
pdftocairo -r 170 PAGE IMAGES.  *** pdftotext DROPS the letter nu ***, which turns
"(5 nu + 2)" into "(5 + 2)"; reading the text layer would have put nu on the wrong
summand in all six coefficients of the quartic and produced a spurious CAL FAIL.
"""
from fractions import Fraction as F

# --------------------------------------------------------------------------------------
# exact arithmetic in K = Q(nu) = Q[t]/(t^2 + t + 2)         nu = (-1 + sqrt(-7))/2
# --------------------------------------------------------------------------------------
class K:
    """a + b*nu  with a,b in Q;  nu^2 = -nu - 2."""
    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a = F(a); self.b = F(b)

    def __add__(s, o):
        o = K.c(o); return K(s.a + o.a, s.b + o.b)
    __radd__ = __add__

    def __neg__(s):
        return K(-s.a, -s.b)

    def __sub__(s, o):
        return s + (-K.c(o))

    def __rsub__(s, o):
        return K.c(o) + (-s)

    def __mul__(s, o):
        o = K.c(o)
        # (a+b n)(c+d n) = ac + (ad+bc) n + bd n^2,  n^2 = -n-2
        return K(s.a * o.a - 2 * s.b * o.b, s.a * o.b + s.b * o.a - s.b * o.b)
    __rmul__ = __mul__

    def inv(s):
        # norm = (a+b n)(a + b nbar);  nbar = -1-n ;  N = a^2 - ab + 2b^2
        n = s.a * s.a - s.a * s.b + 2 * s.b * s.b
        assert n != 0, "division by zero in K"
        # conjugate of a+b*nu is a + b*(-1-nu) = (a-b) - b*nu
        return K((s.a - s.b) / n, -s.b / n)

    def __truediv__(s, o):
        return s * K.c(o).inv()

    def __rtruediv__(s, o):
        return K.c(o) * s.inv()

    def __eq__(s, o):
        o = K.c(o); return s.a == o.a and s.b == o.b

    def is0(s):
        return s.a == 0 and s.b == 0

    def __pow__(s, n):
        r = K(1)
        for _ in range(n):
            r = r * s
        return r

    def __repr__(s):
        if s.b == 0: return f"{s.a}"
        if s.a == 0: return f"{s.b}*nu"
        return f"({s.a} + {s.b}*nu)"

    @staticmethod
    def c(o):
        return o if isinstance(o, K) else K(o)

    def cx(s, prec=80):
        """complex embedding with sqrt(-7) = +i sqrt7 (mpmath)."""
        import mpmath as mp
        mp.mp.dps = prec
        nu = (mp.mpf(-1) + mp.sqrt(mp.mpf(-7))) / 2
        return mp.mpf(s.a.numerator) / s.a.denominator + (mp.mpf(s.b.numerator) / s.b.denominator) * nu


NU = K(0, 1)
ONE = K(1)


def kk(a, b):
    """the printed pattern (a*nu + b)  ->  b + a*nu."""
    return K(b, a)


# --------------------------------------------------------------------------------------
# PRINTED DATA  (KMSV p.50 and p.52, read from page images)
# --------------------------------------------------------------------------------------
# quartic:  sum  coeff * f^i g^j h^k  = 0    (monomials keyed by (i,j,k), i+j+k = 4)
QUARTIC = {
    (3, 0, 1): kk(0, 11),      # 11 f^3 h
    (2, 2, 0): kk(0, -11),     # -11 f^2 g^2
    (2, 0, 2): kk(5, 2),       # (5nu + 2) f^2 h^2
    (1, 2, 1): kk(-10, 29),    # (-10nu + 29) f g^2 h
    (1, 0, 3): kk(-25, -10),   # (-25nu - 10) f h^3
    (0, 4, 0): kk(5, 2),       # (5nu + 2) g^4
    (0, 2, 2): kk(-8, -12),    # (-8nu - 12) g^2 h^2
    (0, 0, 4): kk(-21, 18),    # (-21nu + 18) h^4
}
# p_i(y) as coefficient lists indexed by the power of y
P2 = {4: kk(-55, -154), 3: kk(-77, -110), 2: kk(187, -638), 1: kk(385, 550)}
P1 = {6: kk(55, 154), 4: kk(-44, 440), 3: kk(202, 380), 2: kk(-715, 990), 1: kk(-570, -668)}
P0 = {7: kk(77, 110), 6: kk(-308, -264), 5: kk(-1049, -1590), 4: kk(2112, -3520),
      3: kk(3299, 3634), 2: kk(1980, 4840), 1: kk(-2535, 1846), 0: kk(-616, -880)}
DEN_C = K(44)          # phi = (p2 x^2 + p1 x + p0) / (44 (y - nu)^7)

ALL15 = [(i, j, 4 - i - j) for i in range(5) for j in range(5 - i)]

R = {}          # results


def note(k, v):
    R[k] = v
    print(f"  {k:<52} {v}")


def polyval(p, y):
    s = K(0)
    for e, c in p.items():
        s = s + c * (y ** e)
    return s


print("=" * 78)
print("A0  field and transcription")
print("=" * 78)
note("nu^2 + nu + 2 == 0", (NU * NU + NU + K(2)).is0())
note("printed quartic support (of 15 monomials)", sorted(QUARTIC.keys()))
note("n_monomials_present", len(QUARTIC))
note("f^4 coefficient is absent (=> (1:0:0) on X)", (4, 0, 0) not in QUARTIC)
odd_g = [m for m in QUARTIC if m[1] % 2 == 1]
note("monomials of ODD degree in g", odd_g)
note("A0-iota: (f:g:h)->(f:-g:h) preserves the quartic", len(odd_g) == 0)

print()
print("=" * 78)
print("A1  the three special points lie on the printed quartic")
print("=" * 78)


def Qval(f, g, h):
    s = K(0)
    for (i, j, k), c in QUARTIC.items():
        s = s + c * (f ** i) * (g ** j) * (h ** k)
    return s


P0pt = (K(1), K(0), K(0))
P1pt = (K(0), -NU, K(1))
PIpt = (K(0), NU, K(1))
note("Q(1:0:0)   [= phi^{-1}(0)]", Qval(*P0pt))
note("Q(0:-nu:1) [= phi^{-1}(1)]", Qval(*P1pt))
note("Q(0:nu:1)  [= phi^{-1}(inf)]", Qval(*PIpt))
note("A1_all_three_on_curve",
     Qval(*P0pt).is0() and Qval(*P1pt).is0() and Qval(*PIpt).is0())

print()
print("=" * 78)
print("A2  the polar line  L_inf : g = nu*h   meets X in  P_0 + P_inf + R_1 + R_2")
print("=" * 78)
# restrict Q to g = c*h  ->  a cubic in f with coefficients in K (times powers of h)


def restrict_line(c):
    """Q(f, c*h, h) = sum_i A_i f^i h^{4-i};  return [A_0..A_3] (A_4 = 0 always)."""
    A = [K(0)] * 5
    for (i, j, k), co in QUARTIC.items():
        A[i] = A[i] + co * (c ** j)
    return A


Ainf = restrict_line(NU)
note("Q|_{g=nu h} coefficients [f^0..f^4]", Ainf)
note("A2-a  f^4 and f^0 coefficients vanish", Ainf[4].is0() and Ainf[0].is0())
# so Q|_L = f*h*(A3 f^2 + A2 f h + A1 h^2)   with the h factor implicit in the grading
note("A2-b  factor f  <=> P_inf=(0:nu:1) on L", Ainf[0].is0())
note("residual quadratic  A3 f^2 + A2 f + A1", (Ainf[3], Ainf[2], Ainf[1]))

print()
print("=" * 78)
print("A3  ** THE DECISIVE EXACT TEST **   div(phi) = 7 P_0 - 7 P_inf  forces")
print("    (p2(nu) : p1(nu) : p0(nu))  ==  (A3 : A2 : A1)")
print("=" * 78)
print("""  reason: div(44(y-nu)^7)|_X = 7(P_0 + P_inf + R_1 + R_2), so for phi to have
  divisor 7P_0 - 7P_inf the numerator N = p2 x^2 + p1 x + p0 must vanish to order 7
  at R_1 and R_2.  On the line g = nu h the numerator restricts to the QUADRATIC
  p2(nu) f^2 + p1(nu) f + p0(nu) (in the chart h=1), and R_1,R_2 are exactly the
  roots of A3 f^2 + A2 f + A1.  Two quadratics with the same two roots are
  proportional.  This probes p1(nu) -- i.e. exactly the coefficient list whose y^5
  entry the spec flagged as a suspected transcription loss.""")
p2nu, p1nu, p0nu = polyval(P2, NU), polyval(P1, NU), polyval(P0, NU)
note("p2(nu)", p2nu)
note("p1(nu)", p1nu)
note("p0(nu)", p0nu)
lam = p2nu / Ainf[3]
note("lambda := p2(nu)/A3", lam)
d1 = p1nu - lam * Ainf[2]
d0 = p0nu - lam * Ainf[1]
note("p1(nu) - lambda*A2", d1)
note("p0(nu) - lambda*A1", d0)
note("A3_PROPORTIONAL (exact)", d1.is0() and d0.is0())

print()
print("=" * 78)
print("A4  the same test for phi - 1 on the line g = -nu*h  (P_1 side)")
print("=" * 78)
Am = restrict_line(-NU)
note("Q|_{g=-nu h} coefficients [f^0..f^4]", Am)
note("A4-a  f^4 and f^0 coefficients vanish", Am[4].is0() and Am[0].is0())
# iota maps the line g=nu h to g=-nu h, so A4 should mirror A2 exactly
note("A4-b  A|_{-nu} == A|_{nu} (forced by iota)", all(Am[i] == Ainf[i] for i in range(5)))
# div(phi-1) = 7P_1 - 7P_inf  =>  N - D vanishes to order 7 at the two residual points
# of the line g = -nu h.   On that line D = 44(-nu-nu)^7 = 44*(-2nu)^7 = -5632 nu^7.
Dm = DEN_C * ((-NU - NU) ** 7)
note("D on the line g=-nu h  (constant in f)", Dm)
q2, q1, q0 = polyval(P2, -NU), polyval(P1, -NU), polyval(P0, -NU) - Dm
note("(p2(-nu), p1(-nu), p0(-nu) - D)", (q2, q1, q0))
lam2 = q2 / Am[3]
e1 = q1 - lam2 * Am[2]
e0 = q0 - lam2 * Am[1]
note("lambda' := p2(-nu)/A3", lam2)
note("p1(-nu)     - lambda'*A2", e1)
note("p0(-nu) - D - lambda'*A1", e0)
note("A4_PROPORTIONAL (exact)", e1.is0() and e0.is0())

print()
print("=" * 78)
print("A5  what a y^5 term in p_1 would have done  (counterfactual for the quarantine)")
print("=" * 78)
# if the printed p1 had lost a term  c * y^5,  A3 would read  p1(nu) + c*nu^5
n5 = NU ** 5
print(f"  nu^5 = {n5}")
print("  A3 requires  p1(nu) = lambda*A2 exactly; a lost term c*y^5 shifts p1(nu) by c*nu^5,")
print("  which is nonzero for every c != 0 (nu^5 is a unit).  A3 therefore has NO blind spot")
print("  at the flagged position: it would have detected any nonzero y^5 coefficient.")
note("A5_test_is_sensitive_to_the_flagged_slot", not n5.is0())
# same for the two absent constant terms
note("A5_p2_const_slot_sensitive (nu^0 = 1)", True)
note("A5_p1_const_slot_sensitive (nu^0 = 1)", True)

print()
print("=" * 78)
print("A6  s-free (PGL_3-diagonal-invariant) ratios of the printed quartic")
print("=" * 78)
print("""  Our echelon basis uses the variable w/rho, KMSV's uses Theta*w.  If both put the
  pivots at n = 0,1,2 then the two bases differ by the DIAGONAL A = diag(1, s, s^2),
  s = Theta*rho, which multiplies the monomial f^i g^j h^k by s^(j + 2k).  Ratios of
  coefficients inside one (j+2k) class are therefore independent of s AND of the
  overall scale: they are predictions our computation must reproduce EXACTLY.""")
cls = {}
for m, c in QUARTIC.items():
    cls.setdefault(m[1] + 2 * m[2], []).append((m, c))
inv = {}
for wgt in sorted(cls):
    ms = cls[wgt]
    print(f"  weight {wgt}: " + ", ".join(f"f^{i}g^{j}h^{k}" for (i, j, k), _ in ms))
    base = ms[0]
    for m, c in ms[1:]:
        r = c / base[1]
        inv[f"{m}/{base[0]}"] = r
        print(f"      ratio {m} / {base[0]} = {r}")
note("A6_n_s_free_ratios", len(inv))
R["A6_ratios"] = {k: (str(v.a), str(v.b)) for k, v in inv.items()}

print()
print("=" * 78)
print("A7  monomial support of the printed phi (for the ben3 receipt)")
print("=" * 78)
note("p2 support (powers of y)", sorted(P2))
note("p1 support (powers of y)", sorted(P1))
note("p0 support (powers of y)", sorted(P0))
note("p2 has no constant term", 0 not in P2)
note("p1 has no y^5 and no constant term", 5 not in P1 and 0 not in P1)
note("p0 is full (all of y^0..y^7)", sorted(P0) == list(range(8)))

print()
print("=" * 78)
print("VERDICT of step A")
print("=" * 78)
ok = R["A1_all_three_on_curve"] and R["A3_PROPORTIONAL (exact)"] and R["A4_PROPORTIONAL (exact)"]
print(f"  A1 (three points on X)                      : {R['A1_all_three_on_curve']}")
print(f"  A3 (divisor test for phi, exact in Q(nu))   : {R['A3_PROPORTIONAL (exact)']}")
print(f"  A4 (divisor test for phi-1, exact in Q(nu)) : {R['A4_PROPORTIONAL (exact)']}")
print(f"  A5 (the test SEES the flagged y^5 slot)     : {R['A5_test_is_sensitive_to_the_flagged_slot']}")
print()
if ok:
    print("  ==> the printed p_1 with NO y^5 term and NO constant term is INTERNALLY")
    print("      CONSISTENT with div(phi)=7P_0-7P_inf and div(phi-1)=7P_1-7P_inf.")
    print("      The pre-registered typo suspicion is NOT confirmed: the absent")
    print("      coefficients are genuinely zero, not lost in transcription.")
else:
    print("  ==> INCONSISTENT -- escalate under the quarantine rule.")

import json, sys
out = {k: (str(v) if not isinstance(v, (bool, int, list, dict)) else v) for k, v in R.items()}
out = {k: (v if not isinstance(v, list) else [str(x) for x in v]) for k, v in out.items()}
with open(__file__.replace(".py", "_out.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print(f"\nwrote {__file__.replace('.py', '_out.json')}")
