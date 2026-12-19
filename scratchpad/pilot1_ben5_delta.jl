# PILOT-1 ben5 -- step (a): the DELTA side.  KMSV (4.9)-(4.16) power series for the
# Delta-hauptmodul phi at the elliptic point p = z_a = i, in the disc coordinate
# w = (z-i)/(z+i).
#
# ben3 computed only A,B,C,kappa and did NOT do the reversion.  This script
#  (i)  re-derives A,B,C from KMSV (4.10) as EXACT rationals, for BOTH orderings
#       (a,b,c) = (3,7,2) [engine/kite-consistent] and (3,2,7) [what ben3 actually used],
#  (ii) records the local-exponent test that decides between them,
#  (iii) builds psihat(s) = s*G(s^a) with G = F1/F2num in Q[[t]], t = s^a   (psi = kappa*psihat),
#  (iv) reverts to get phi(w) in Q[[(w/kappa)^a]] and cross-checks KMSV (4.16)'s
#       explicit second coefficient,
#  (v)  computes kappa from (4.13) and cross-checks its value against the radius of
#       convergence of the phi series and against phi(w_b) = 1.
#
# NOTE (primary-source finding, machine-checkable): the inline identity printed on KMSV p.34,
#   "2 - C - (1+A-C) = C - A - B = (1+1/a) - (1+1/a+1/b) = 1/c > 0",
# is a TYPO.  From (4.10), A+B = 1 + 1/a - 1/b exactly, so C - A - B = 1/b, not 1/c.
# (The exponent difference at t=inf is B-A = 1/c.)  ben3 trusted the printed line and
# therefore fed (b,c) = (2,7) into (4.10) while using mu from the (b,c) = (7,2) kite.

using Nemo, Printf, JSON3
setprecision(BigFloat, 256)
const BF = BigFloat
const QR = Rational{BigInt}

# ---------------------------------------------------------------------------------------
# KMSV (4.10)
abc_params(a, b, c) = ( QR(1,2)*(1 + QR(1,a) - QR(1,b) - QR(1,c)),
                        QR(1,2)*(1 + QR(1,a) - QR(1,b) + QR(1,c)),
                        1 + QR(1,a) )

println("=== KMSV (4.10) parameters, both candidate orderings ===")
for (a,b,c) in ((3,7,2), (3,2,7))
    A,B,C = abc_params(a,b,c)
    @printf("  (a,b,c)=(%d,%d,%d) : A=%s  B=%s  C=%s   C-A-B=%s (=1/b? %s)   B-A=%s (=1/c? %s)\n",
            a,b,c, string(A), string(B), string(C),
            string(C-A-B), string(C-A-B == QR(1,b)), string(B-A), string(B-A == QR(1,c)))
end

# ---- the engine's ordering: kite has z_b = t*i ON the imaginary axis (ben2/BelyiEngine),
# ---- and KMSV (4.13) requires exactly that (z_a = i, z_b = mu*i, Prop 2.5).
const a_k, b_k, c_k = 3, 7, 2
const A, B, C = abc_params(a_k, b_k, c_k)
println("\nADOPTED (engine/kite-consistent): (a,b,c) = ($a_k,$b_k,$c_k),  A=$A  B=$B  C=$C")
println("ben3 used B = ", abc_params(3,2,7)[2], "  <-- (a,b,c)=(3,2,7); MATERIAL CORRECTION")

# ---------------------------------------------------------------------------------------
# hypergeometric series coefficients in Q
poch(x::QR, n::Int) = (p = QR(1); for i in 0:n-1; p *= (x + i); end; p)
Fcoeffs(A::QR, B::QR, C::QR, M::Int) =
    [poch(A,n)*poch(B,n)/(poch(C,n)*QR(factorial(big(n)))) for n in 0:M]

function sdiv(u::Vector{QR}, v::Vector{QR}, M::Int)   # u/v truncated to order M
    q = zeros(QR, M+1)
    for n in 0:M
        s = u[n+1]
        for j in 1:n; s -= v[j+1]*q[n-j+1]; end
        q[n+1] = s/v[1]
    end
    q
end

const MT = 26                      # order in t
f1c = Fcoeffs(A, B, C, MT)
f2c = Fcoeffs(1+A-C, 1+B-C, 2-C, MT)
G   = sdiv(f1c, f2c, MT)           # G(t) = F1/F2num in Q[[t]],  G(0)=1
@assert G[1] == 1

# psihat(s) = s * G(s^a)   (psi = kappa * psihat);  only exponents = 1 mod a are nonzero
const MS = a_k*MT + 1
psihat = zeros(QR, MS+1)
for n in 0:MT
    e = a_k*n + 1
    e <= MS && (psihat[e+1] = G[n+1])
end
println("\npsihat(s) = s*G(s^$a_k) to order s^$MS ; first coefficients (exponent => coeff):")
for e in 0:10
    psihat[e+1] != 0 && @printf("   s^%-2d : %s\n", e, string(psihat[e+1]))
end

# ---------------------------------------------------------------------------------------
# (iv) reversion (only for the KMSV (4.16) cross-check and the radius diagnostic)
function revert_series(S::Vector{QR}, M::Int)     # S(s) = s + ... , returns T with S(T(u)) = u
    @assert S[1] == 0 && S[2] == 1
    T = zeros(QR, M+1); T[2] = 1
    for m in 2:M
        # compose S(T) mod u^{m+1}
        comp = zeros(QR, M+1); pw = zeros(QR, M+1); pw[1] = 1
        for k in 1:M
            nw = zeros(QR, M+1)
            for i in 0:M, j in 0:M-i
                (pw[i+1] == 0 || T[j+1] == 0) && continue
                nw[i+j+1] += pw[i+1]*T[j+1]
            end
            pw = nw
            S[k+1] == 0 && continue
            for i in 0:M; comp[i+1] += S[k+1]*pw[i+1]; end
        end
        T[m+1] -= comp[m+1]
    end
    T
end

const MU_ORD = 16
Trev = revert_series(psihat, MU_ORD)               # s = T(u), u = w/kappa
# phi = s^a as a series in u
function spow(T::Vector{QR}, a::Int, M::Int)
    r = zeros(QR, M+1); r[1] = 1
    for _ in 1:a
        nw = zeros(QR, M+1)
        for i in 0:M, j in 0:M-i
            (r[i+1] == 0 || T[j+1] == 0) && continue
            nw[i+j+1] += r[i+1]*T[j+1]
        end
        r = nw
    end
    r
end
phiu = spow(Trev, a_k, MU_ORD)
println("\nphi(w) = sum_m c_m (w/kappa)^(a m)   [KMSV (4.16)];  computed c_m (EXACT in Q):")
for m in 1:div(MU_ORD, a_k)
    @printf("   c_%d = %s\n", m, string(phiu[a_k*m+1]))
end
nonlac = maximum(abs(phiu[n+1]) for n in 0:MU_ORD if n % a_k != 0)
println("   max |coeff| off the a-lattice (must be 0) : ", nonlac)
println("   c_1 == 1 ? ", phiu[a_k+1] == 1)

kmsv416_c2 = a_k*(C*(1+A-C)*(1+B-C) - A*B*(2-C))/(C*(2-C))
println("\n[cross-check vs KMSV (4.16) closed form for the second coefficient]")
println("   (4.16) a(C(1+A-C)(1+B-C) - AB(2-C))/(C(2-C)) = ", kmsv416_c2)
println("   our reverted c_2                             = ", phiu[2*a_k+1])
println("   AGREE ? ", kmsv416_c2 == phiu[2*a_k+1])

# ---------------------------------------------------------------------------------------
# kappa via (4.13), and the kite geometry (independently recomputed here)
const PI_BF = BF(pi)
let Ae = PI_BF/a_k, Be = PI_BF/b_k, Ce = PI_BF/c_k
    global mu_kite, xc, yc
    l  = (cos(Ae)*cos(Be) + cos(Ce))/(sin(Ae)*sin(Be))
    mu_kite = l + sqrt(l^2 - 1)
    cotA = cos(Ae)/sin(Ae); cotB = cos(Be)/sin(Be); cscA = 1/sin(Ae)
    xc = (mu_kite^2 - 1)/(2*(cotA + mu_kite*cotB))
    yc = sqrt(cscA^2 - (xc - cotA)^2)
end
wcoord(z) = (z - BF(0)*im - im)/(z + im)
const w_b = (mu_kite - 1)/(mu_kite + 1)
const w_c = (Complex{BF}(xc, yc) - im)/(Complex{BF}(xc, yc) + im)
@printf("\nkite (recomputed, (a,b,c)=(%d,%d,%d)) : mu = z_b/i = %.40f\n", a_k, b_k, c_k, mu_kite)
@printf("   z_c = %.30f + %.30f i\n", xc, yc)
@printf("   |w_b| = %.40f   (w_b real = %.40f)\n", abs(w_b), w_b)
@printf("   |w_c| = %.40f\n", abs(w_c))
@printf("   ben3 published mu = 1.8601771731238944749314097497601112818107876 ; |diff| = %.3e\n",
        abs(mu_kite - BF("1.8601771731238944749314097497601112818107876")))

RR = ArbField(400)
tobf(x::ArbFieldElem) = BF(x)
arb(q::QR) = RR(numerator(q))//RR(denominator(q))
kappa = BF(w_b) * tobf( gamma(arb(2-C))*gamma(arb(C-A))*gamma(arb(C-B)) /
                       (gamma(arb(1-A))*gamma(arb(1-B))*gamma(arb(C))) )
@printf("\nkappa (KMSV 4.13, engine ordering (3,7,2)) = %.45f\n", kappa)
kappa_ben3 = let (A3,B3,C3) = abc_params(3,2,7)
    BF(w_b) * tobf( gamma(arb(2-C3))*gamma(arb(C3-A3))*gamma(arb(C3-B3)) /
                   (gamma(arb(1-A3))*gamma(arb(1-B3))*gamma(arb(C3))) )
end
@printf("kappa with ben3's (3,2,7) parameters      = %.45f\n", kappa_ben3)
@printf("ben3 published kappa                      = %s\n", "0.2152671110929914788484743638669691293162329")
@printf("   |ben3 published - our (3,2,7) recompute| = %.3e   (identifies ben3's branch)\n",
        abs(kappa_ben3 - BF("0.2152671110929914788484743638669691293162329")))

# ---------------------------------------------------------------------------------------
# (v) two INDEPENDENT numerical checks on kappa (neither uses Gamma-functions)
#  (1) radius of convergence of phi(w) must equal |w_c| (nearest pole of phi = the order-2 point)
#  (2) phi(w_b) must equal 1
phiu_bf = [BF(phiu[n+1]) for n in 0:MU_ORD]
println("\n[check 1] radius of convergence of phi in u, from |c_m|^(-1/(a m)) :")
Ru_est = BF(0)
for m in 2:div(MU_ORD, a_k)
    c = abs(phiu_bf[a_k*m+1]); c == 0 && continue
    r = c^(BF(-1)/(a_k*m)); Ru_est = r
    @printf("   m=%d : |c_m|^(-1/(a m)) = %.20f    kappa*that = %.20f\n", m, r, kappa*r)
end
@printf("   |w_c| = %.20f    (target)\n", abs(w_c))

# phi(w_b): evaluate the reverted series at u = w_b/kappa (needs |w_b| < |w_c|)
ub = BF(w_b)/kappa
sphi = sum(phiu_bf[n+1]*ub^n for n in 0:MU_ORD)
@printf("\n[check 2] phi(w_b) from the %d-term reversion = %.20f   (target 1)  |diff| = %.3e\n",
        MU_ORD, sphi, abs(sphi - 1))
println("   (|w_b|/|w_c| = ", Float64(abs(w_b)/abs(w_c)), " ; convergence is slow, this is a magnitude check)")

open(joinpath(@__DIR__, "pilot1_ben5_delta_out.json"), "w") do io
    JSON3.pretty(io, Dict(
      "abc_adopted" => [a_k,b_k,c_k], "A" => string(A), "B" => string(B), "C" => string(C),
      "abc_ben3" => [3,2,7], "B_ben3" => string(abc_params(3,2,7)[2]),
      "kmsv_p34_inline_identity_typo" => "printed 'C-A-B = 1/c'; from (4.10) A+B = 1+1/a-1/b so C-A-B = 1/b. B-A = 1/c.",
      "MT" => MT, "MS" => MS,
      "psihat_coeffs_num" => [string(numerator(x)) for x in psihat],
      "psihat_coeffs_den" => [string(denominator(x)) for x in psihat],
      "phi_c_m" => [string(phiu[a_k*m+1]) for m in 1:div(MU_ORD,a_k)],
      "kmsv416_c2_closed_form" => string(kmsv416_c2),
      "kmsv416_c2_agrees" => kmsv416_c2 == phiu[2*a_k+1],
      "mu_kite" => string(mu_kite), "w_b" => string(w_b),
      "w_c_re" => string(real(w_c)), "w_c_im" => string(imag(w_c)), "abs_w_c" => string(abs(w_c)),
      "kappa" => string(kappa), "kappa_ben3_branch" => string(kappa_ben3),
      "phi_at_w_b" => string(sphi)))
end
println("\nwrote pilot1_ben5_delta_out.json ; DONE")
