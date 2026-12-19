#!/usr/bin/env python3
# PILOT-2 ben5 -- shared library (L7': construction of phi and rational recognition).
#
# spec  = scratchpad/pilot2_spec_v1.md v1.1 (sha16 1ff1b9713d2d9207) sec.4.4 / sec.5 G-6'
# ruling 1805 (ben5 dispatch).  Precedence (ruling 1801): the machine values certified by
# ben1..ben4 OVERRIDE the spec's printed literals.
#
# INPUT (all sha16-checked by the caller):
#   scratchpad/pilot2_ben4_a_basis_k2N{717,538}_out.json   full echelon basis of S_2(Gamma')
#   scratchpad/pilot2_ben4_e_L6_k2N{717,538}_out.json      Q (10) and C (20) coefficients
#   scratchpad/pilot2_ben4_f_S3_k2N{717,538}_out.json      the order-3 A (float64 seed only)
#
# CONVENTIONS (frozen here, before any ben5 number is read):
#   v            := w / rho   -- the disc coordinate rescaled so the series is sum_n bt_n v^n
#   S_i(v)       := sum_n bt_{i,n} v^n ,  echelon: S_i = v^{i-1} + O(v^4)   (pivots 0,1,2,3)
#   P(v)         := (S_1 : S_2 : S_3 : S_4) in P^3   -- the canonical embedding
#   P_0          =  P(0) = (1:0:0:0)  EXACTLY
#   iota         =  diag(-1,+1,-1,+1) on the echelon basis  (ben4 handover; v -> -v)
#   zeta         :=  exp(2 pi i / 9);  the delta_a-orbit of v is {zeta^j v}_{j=0..8}
#                   (delta_a rotates the disc by a PRIMITIVE 9th root, so the ORBIT SET is the
#                    same whichever primitive root it is -- no choice is being made here)
#   wt(bt_{i,n}) := n - (i-1)   [spec sec.4.4 (d1)]
#   wt(X^e)      := e_2 + 2 e_3 + 3 e_4   for a monomial in the echelon coordinates
import json, os, hashlib
from mpmath import mp, mpf, mpc, matrix

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

MON2 = [(i, j) for i in range(1, 5) for j in range(i, 5)]                      # 10
MON3 = [(i, j, k) for i in range(1, 5) for j in range(i, 5) for k in range(j, 5)]  # 20
POS2 = {t: c for c, t in enumerate(MON2)}
POS3 = {t: c for c, t in enumerate(MON3)}


def mname(t):
    return "".join("X%d" % i for i in t)


def wt_mon(t):
    return sum(i - 1 for i in t)


def iota_sign(t):
    return (-1) ** sum(1 for i in t if i in (1, 3))


def sha16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def load_basis(tag):
    p = os.path.join(HERE, "pilot2_ben4_a_basis_%s_out.json" % tag)
    d = json.load(open(p, encoding="utf-8"))
    re_, im_ = d["basis_btilde_re"], d["basis_btilde_im"]
    B = [[mpc(mpf(re_[i][n]), mpf(im_[i][n])) for n in range(len(re_[i]))] for i in range(4)]
    return B, d, p


def load_L6(tag):
    p = os.path.join(HERE, "pilot2_ben4_e_L6_%s_out.json" % tag)
    d = json.load(open(p, encoding="utf-8"))
    Q = [mpc(mpf(a), mpf(b)) for a, b in zip(d["sym2"]["Q_re"], d["sym2"]["Q_im"])]
    C = [mpc(mpf(a), mpf(b)) for a, b in zip(d["sym3"]["C_re"], d["sym3"]["C_im"])]
    return Q, C, d, p


def load_S3(tag):
    p = os.path.join(HERE, "pilot2_ben4_f_S3_%s_out.json" % tag)
    d = json.load(open(p, encoding="utf-8"))
    s = d["solution"]
    return s, d, p


# ---------------------------------------------------------------------------------------
# series evaluation (Horner, truncation optional)
# ---------------------------------------------------------------------------------------
def evalS(bt, v, ntr=0):
    n = len(bt) if ntr == 0 else min(ntr, len(bt))
    s = mpc(0)
    for j in range(n - 1, -1, -1):
        s = s * v + bt[j]
    return s


def Pvec(B, v, ntr=0):
    return [evalS(B[i], v, ntr) for i in range(4)]


def evmon(P, t):
    r = mpc(1)
    for i in t:
        r *= P[i - 1]
    return r


def evform(coef, P, mons):
    s = mpc(0)
    scale = mpf(0)
    for c, t in enumerate(mons):
        z = coef[c] * evmon(P, t)
        s += z
        scale = max(scale, abs(z))
    return s, scale


# ---------------------------------------------------------------------------------------
# substitution of a 4x4 matrix into a quadratic / cubic form:  (F o A)(X) = F(A X)
# ---------------------------------------------------------------------------------------
def subst2(Qc, A):
    out = [mpc(0)] * 10
    for c, t in enumerate(MON2):
        if Qc[c] == 0:
            continue
        for p in range(1, 5):
            for q in range(1, 5):
                out[POS2[(min(p, q), max(p, q))]] += Qc[c] * A[t[0] - 1][p - 1] * A[t[1] - 1][q - 1]
    return out


def subst3(Cc, A):
    out = [mpc(0)] * 20
    for c, t in enumerate(MON3):
        if Cc[c] == 0:
            continue
        for p in range(1, 5):
            for q in range(1, 5):
                for r in range(1, 5):
                    out[POS3[tuple(sorted((p, q, r)))]] += (
                        Cc[c] * A[t[0] - 1][p - 1] * A[t[1] - 1][q - 1] * A[t[2] - 1][r - 1]
                    )
    return out


def matvec(A, x):
    return [sum(A[i][j] * x[j] for j in range(4)) for i in range(4)]


def matmul(A, Bm):
    return [[sum(A[i][k] * Bm[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


# ---------------------------------------------------------------------------------------
# dense linear algebra in mpmath:  column-pivoted modified Gram-Schmidt (same detector as
# ben2/ben4: pivot norms + ABSOLUTE FLOOR criterion, ruling 1803(a)).
# ---------------------------------------------------------------------------------------
def rrqr(Arows):
    """Arows : list of rows (lists of mpc).  Returns (piv, pivnorms, R) with R[step][col]."""
    M = len(Arows)
    n = len(Arows[0])
    Cm = [[Arows[i][j] for j in range(n)] for i in range(M)]
    R = [[mpc(0)] * n for _ in range(n)]
    piv, pivnorms, used = [], [], [False] * n
    for step in range(min(M, n)):
        jb, nb = -1, mpf(-1)
        for j in range(n):
            if used[j]:
                continue
            nj = mp.sqrt(sum(abs(Cm[i][j]) ** 2 for i in range(M)))
            if nj > nb:
                nb, jb = nj, j
        if jb < 0 or nb <= 0:
            break
        pivnorms.append(nb)
        used[jb] = True
        piv.append(jb)
        q = [Cm[i][jb] / nb for i in range(M)]
        R[step][jb] = nb
        for i in range(M):
            Cm[i][jb] = mpc(0)
        for j in range(n):
            if used[j]:
                continue
            c = sum(mp.conj(q[i]) * Cm[i][j] for i in range(M))
            R[step][j] = c
            for i in range(M):
                Cm[i][j] -= c * q[i]
    return piv, pivnorms, R


def kernel_basis(piv, R, r, n):
    """back-substitution kernel basis (identical scheme to pilot2_ben2_lib.jl)"""
    pv = piv[:r]
    free = [c for c in range(n) if c not in set(pv)]
    K = []
    for c in free:
        al = [mpc(0)] * r
        for i in range(r - 1, -1, -1):
            s = R[i][c]
            for l in range(i + 1, r):
                s -= R[i][pv[l]] * al[l]
            al[i] = s / R[i][pv[i]]
        v = [mpc(0)] * n
        v[c] = mpc(1)
        for l in range(r):
            v[pv[l]] = -al[l]
        K.append(v)
    return K


def analyse(rows, D):
    """equilibrate columns, rrqr, kernel dimension by the ABSOLUTE FLOOR 10^(-D/2)"""
    n = len(rows[0])
    cs = [mp.sqrt(sum(abs(r[j]) ** 2 for r in rows)) for j in range(n)]
    cs = [c if c > 0 else mpf(1) for c in cs]
    As = [[r[j] / cs[j] for j in range(n)] for r in rows]
    piv, pn, R = rrqr(As)
    thr = pn[0] * mpf(10) ** (-mpf(D) / 2)
    kabs = sum(1 for x in pn if x < thr) + (n - len(pn))
    ratios = [pn[j] / pn[j + 1] for j in range(len(pn) - 1)]
    jb = max(range(len(ratios)), key=lambda j: ratios[j]) if ratios else -1
    kgap = n - (jb + 1) if jb >= 0 else 0
    runner = max([ratios[j] for j in range(len(ratios)) if j != jb], default=mpf(0))
    return dict(piv=piv, pn=pn, R=R, cs=cs, n=n, kabs=kabs, kgap=kgap,
                gap=(ratios[jb] if jb >= 0 else mpf(0)), runner=runner)


def kervecs(a, kdim):
    r = a["n"] - kdim
    K = kernel_basis(a["piv"], a["R"], r, a["n"])
    return [[v[j] / a["cs"][j] for j in range(a["n"])] for v in K]


def normalise(v):
    nn = mp.sqrt(sum(abs(z) ** 2 for z in v))
    v = [z / nn for z in v]
    j = max(range(len(v)), key=lambda i: abs(v[i]))
    ph = mp.conj(v[j]) / abs(v[j])
    return [z * ph for z in v]


def lstsq(rows, rhs):
    """least squares (normal equations with mpmath) -- small systems only"""
    m, n = len(rows), len(rows[0])
    AtA = [[sum(mp.conj(rows[k][i]) * rows[k][j] for k in range(m)) for j in range(n)] for i in range(n)]
    Atb = [sum(mp.conj(rows[k][i]) * rhs[k] for k in range(m)) for i in range(n)]
    # Gaussian elimination with partial pivoting
    Mx = [AtA[i][:] + [Atb[i]] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(Mx[i][c]))
        Mx[c], Mx[p] = Mx[p], Mx[c]
        pivv = Mx[c][c]
        for j in range(c, n + 1):
            Mx[c][j] /= pivv
        for i in range(n):
            if i == c:
                continue
            f = Mx[i][c]
            if f != 0:
                for j in range(c, n + 1):
                    Mx[i][j] -= f * Mx[c][j]
    x = [Mx[i][n] for i in range(n)]
    res = mpf(0)
    scale = mpf(0)
    for k in range(m):
        s = sum(rows[k][j] * x[j] for j in range(n)) - rhs[k]
        res = max(res, abs(s))
        scale = max(scale, abs(rhs[k]), max([abs(rows[k][j] * x[j]) for j in range(n)], default=mpf(0)))
    return x, (res / scale if scale > 0 else res)


# ---------------------------------------------------------------------------------------
# integer LLL  (exact, Gram-Schmidt over Fraction) -- used for the number-field recognition
# ---------------------------------------------------------------------------------------
from fractions import Fraction


def lll(basis, delta=Fraction(99, 100)):
    B = [list(map(int, b)) for b in basis]
    n = len(B)

    def gs(B):
        Bs, mu = [], [[Fraction(0)] * n for _ in range(n)]
        for i in range(n):
            v = [Fraction(x) for x in B[i]]
            for j in range(len(Bs)):
                den = sum(x * x for x in Bs[j])
                if den == 0:
                    mu[i][j] = Fraction(0)
                    continue
                mu[i][j] = sum(Fraction(B[i][k]) * Bs[j][k] for k in range(len(v))) / den
                v = [v[k] - mu[i][j] * Bs[j][k] for k in range(len(v))]
            Bs.append(v)
        return Bs, mu

    Bs, mu = gs(B)
    k = 1
    guard = 0
    while k < n and guard < 20000:
        guard += 1
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > Fraction(1, 2):
                q = int(round(float(mu[k][j])))
                B[k] = [B[k][t] - q * B[j][t] for t in range(len(B[k]))]
                Bs, mu = gs(B)
        nk = sum(x * x for x in Bs[k])
        nk1 = sum(x * x for x in Bs[k - 1])
        if nk >= (delta - mu[k][k - 1] ** 2) * nk1:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            Bs, mu = gs(B)
            k = max(k - 1, 1)
    return B


def recognise_in_field(z, embs, scale_digits, maxden_bits=40):
    """
    Find integers (d, n_0..n_{k-1}) with  d*z = sum_j n_j * embs[j] , d > 0.
    embs = complex embeddings of a Z-basis of the field (embs[0] = 1).
    scale_digits : number of DECIMAL digits we trust in z (from the fit diagnostics,
                   NOT from the answer).  The lattice weight is 10^scale_digits.
    Returns (coeffs, den, residual_abs, lattice_diag) or None.
    """
    k = len(embs)
    C = mp.mpf(10) ** scale_digits
    rows = []
    # unknowns order: (n_0..n_{k-1}, d)   target: sum n_j emb_j - d z = 0
    for j in range(k):
        rows.append([int(mp.nint(C * mp.re(embs[j]))), int(mp.nint(C * mp.im(embs[j])))] +
                    [1 if t == j else 0 for t in range(k + 1)])
    rows.append([int(mp.nint(-C * mp.re(z))), int(mp.nint(-C * mp.im(z)))] +
                [1 if t == k else 0 for t in range(k + 1)])
    red = lll(rows)
    best = None
    for r in red:
        d = r[2 + k]
        if d == 0:
            continue
        coeffs = r[2:2 + k]
        if d < 0:
            d, coeffs = -d, [-c for c in coeffs]
        val = sum(mpf(coeffs[j]) * embs[j] for j in range(k)) / d
        resid = abs(val - z)
        sz = max(abs(d), max(abs(c) for c in coeffs))
        if sz.bit_length() > maxden_bits:
            continue
        cand = (resid, sz, coeffs, d)
        if best is None or cand[0] < best[0]:
            best = cand
    if best is None:
        return None
    resid, sz, coeffs, d = best
    return dict(coeffs=coeffs, den=d, resid=float(resid),
                rel=float(resid / max(abs(z), mpf(1))), size_bits=int(sz).bit_length())


def ratrec(x, digits, maxden=10 ** 12):
    """continued-fraction rational recognition of a REAL mpf, with an honest residual"""
    from fractions import Fraction as F
    f = F(float(mp.re(x))).limit_denominator(maxden)
    # refine with the full precision using continued fractions
    a = mp.re(x)
    p0, q0, p1, q1 = 0, 1, 1, 0
    xx = a
    for _ in range(60):
        ai = int(mp.floor(xx))
        p0, q0, p1, q1 = p1, q1, ai * p1 + p0, ai * q1 + q0
        if q1 > maxden:
            p1, q1 = p0, q0
            break
        r = xx - ai
        if abs(r) < mpf(10) ** (-digits - 4):
            break
        xx = 1 / r
    if q1 == 0:
        return None
    return dict(num=int(p1), den=int(q1), resid=float(abs(a - mpf(p1) / q1)),
                rel=float(abs(a - mpf(p1) / q1) / max(abs(a), mpf(1))))
