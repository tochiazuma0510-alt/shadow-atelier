# PILOT-1 ben5 -- steps (b)-(e): G-5.
#
# Key structural simplification adopted this ben (removes the spec's "invert x(w)" step):
# parametrise BOTH sides by  s := phi^(1/a) = t^(1/3).  Then
#       w  = psi(s) = kappa * s * G(s^3)          [Delta side, KMSV (4.14)/(4.16)]
#       x  = x(w) = f_2(w)/f_1(w)                 [Gamma side, ben4 echelon basis]
#       X(s) := x(psi(s)) = kappa*s + O(s^2)
#       phi_ours = s^3   BY CONSTRUCTION.
# No series reversion of x(w) is needed anywhere.
#
# G-5 statement tested:   phi_ours(x) = Phi_L(m(x))  for a Mobius m on the SOURCE,
# where Phi_L := D/(D-N) = 1/(1 - phi_LMFDB) is the LMFDB map put in the ENGINE's target
# labelling.  Equivalently  t_LMFDB = (phi_ours - 1)/phi_ours  -- the frozen ben4 hypothesis,
# which is machine-CONFIRMED here by the target-labelling scan (only one of the 6 relabellings
# of {0,1,inf} carries the engine's passport 3.3.3 / 7.1.1 / 2.2.2.2.1).
#
# In the s-parametrisation the test is the pure power-series identity
#       Phi_L( Y_0 + a1*X(s)/(1 + e*X(s)) )  ==  s^3 ,
# with Y_0 one of the 3 triple zeros of Phi_L and a1 one of 3 cube roots; a1 and e are fixed
# by the s^3 and s^4 coefficients, EVERY higher coefficient is a free check.

using Nemo, Printf, JSON3, SHA, LinearAlgebra
setprecision(BigFloat, 512)
const BF = BigFloat
const CB = Complex{BigFloat}
const QR = Rational{BigInt}

sha16(p) = bytes2hex(SHA.sha256(read(p)))[1:16]
const HERE = @__DIR__

# =========================== truncated power series utilities ============================
const M = 50                       # we keep s^0 .. s^M
smul(a, b) = (c = zeros(CB, M+1); for i in 0:M, j in 0:M-i; c[i+j+1] += a[i+1]*b[j+1]; end; c)
function spowers(a, kmax)          # a^0 .. a^kmax
    P = Vector{Vector{CB}}(); p = zeros(CB, M+1); p[1] = 1; push!(P, copy(p))
    for _ in 1:kmax; p = smul(p, a); push!(P, copy(p)); end
    P
end
function scompose(f::Vector{CB}, g::Vector{CB})   # f(g(s)), needs g[1] == 0
    @assert abs(g[1]) < 1e-60
    out = zeros(CB, M+1); pw = zeros(CB, M+1); pw[1] = 1
    for n in 0:M
        n > 0 && (pw = smul(pw, g))
        f[n+1] == 0 && continue
        for i in 0:M; out[i+1] += f[n+1]*pw[i+1]; end
    end
    out
end
function sinvunit(a::Vector{CB})   # 1/a for a[1] != 0
    c = zeros(CB, M+1); c[1] = 1/a[1]
    for n in 1:M
        s = CB(0); for j in 1:n; s += a[j+1]*c[n-j+1]; end
        c[n+1] = -s/a[1]
    end
    c
end

# =========================== (0) target side (exact, from BelyiDB) =======================
tgt = JSON3.read(read(joinpath(HERE, "pilot1_ben5_target_out.json"), String))
Rq, Yv = polynomial_ring(QQ, "Y")
toQpoly(v) = sum(QQ(Base.parse(BigInt, split(String(v[i]), "//")[1]),
                    length(split(String(v[i]), "//")) > 1 ? Base.parse(BigInt, split(String(v[i]),"//")[2]) : BigInt(1))*Yv^(i-1)
                 for i in 1:length(v))
Npol = toQpoly(tgt.N_coeffs_lowfirst)
Dpol = toQpoly(tgt.D_coeffs_lowfirst)
println("target N(Y) deg ", degree(Npol), " ; D(Y) deg ", degree(Dpol))

# ---- machine confirmation of the frozen target-labelling hypothesis --------------------
# the 6 Mobius permuting {0,1,inf}:  sigma(z) applied to phi_L.  For each, the ramification
# multiset over (0,1,inf).  Engine requires (3.3.3 / 7.1.1 / 2.2.2.2.1).
# multiplicities OVER C (each irreducible factor of degree d with multiplicity e contributes
# d roots of multiplicity e), plus the point at infinity so that each fibre sums to deg = 9.
function multlist(f, d)
    out = Int[]
    for (g, e) in factor(f); append!(out, fill(e, degree(g))); end
    s = sum(out; init = 0); s < d && push!(out, d - s)
    sort(out, rev = true)
end
function ram_over(numer, denom, d = 9)   # multiplicities over 0, 1, inf of numer/denom
    (multlist(numer, d), multlist(numer - denom, d), multlist(denom, d))
end
mults(f) = sort([e for (_, e) in factor(f)], rev = true)
sig_names = ["z", "1-z", "1/z", "1/(1-z)", "(z-1)/z", "z/(z-1)"]
# sigma(phi_L) as a fraction (num, den) with phi_L = N/D
sig_pairs = [(Npol, Dpol), (Dpol - Npol, Dpol), (Dpol, Npol),
             (Dpol, Dpol - Npol), (Npol - Dpol, Npol), (Npol, Npol - Dpol)]
target_ram = ([3,3,3], [7,1,1], [2,2,2,2,1])
println("\n=== [MU-1 / frozen-hypothesis machine check] 6 target relabellings of {0,1,inf} ===")
hits = Int[]
for (i, (nu, de)) in enumerate(sig_pairs)
    r = ram_over(nu, de)
    ok = r == target_ram
    ok && push!(hits, i)
    @printf("  sigma = %-9s : over0 %-11s over1 %-11s overinf %-13s  engine-passport ? %s\n",
            sig_names[i], string(r[1]), string(r[2]), string(r[3]), ok ? "YES" : "no")
end
println("  => matching relabellings: ", length(hits), "  (", join(sig_names[hits], ", "), ")")
println("  frozen ben4 hypothesis t_LMFDB = (phi-1)/phi  <=>  phi_ours = 1/(1 - t_LMFDB) = sigma_4 : ",
        hits == [4] ? "CONFIRMED (unique)" : "NOT CONFIRMED")

PLn, PLd = Dpol, Dpol - Npol           # Phi_L = D/(D-N)
qcub = [f for (f, e) in factor(Dpol) if e == 3][1]
println("\ncubic q (D = c q^3) : ", qcub)

# ---- roots of q at BigFloat precision (Durand-Kerner + Newton polish) -------------------
qc = [CB(BF(Base.parse(BigInt, string(numerator(coeff(qcub, i))))) /
         BF(Base.parse(BigInt, string(denominator(coeff(qcub, i)))))) for i in 0:degree(qcub)]
pev(c, z) = (s = CB(0); for i in length(c):-1:1; s = s*z + c[i]; end; s)
function dkroots(c)
    n = length(c)-1
    r = [CB(BF("0.4"), BF("0.9"))^k for k in 1:n]
    for _ in 1:400
        for i in 1:n
            d = c[end]; for j in 1:n; j == i && continue; d *= (r[i]-r[j]); end
            r[i] -= pev(c, r[i])/d
        end
    end
    r
end
qroots = dkroots(qc)
println("roots of q (|q(root)| shown):")
for z in qroots; @printf("   %.30f %+.30f i   |q| = %.3e\n", real(z), imag(z), abs(pev(qc, z))); end

# ---- Taylor shift of Phi_L at Y_0 : Psi(v) = Phi_L(Y_0 + v) ----------------------------
cf(p) = [CB(BF(Base.parse(BigInt, string(numerator(coeff(p, i))))) /
            BF(Base.parse(BigInt, string(denominator(coeff(p, i)))))) for i in 0:degree(p)]
const PLn_c, PLd_c = cf(PLn), cf(PLd)
function shift_poly(c::Vector{CB}, y0::CB)          # coefficients of p(y0+v) in v
    n = length(c)-1; out = zeros(CB, n+1)
    for i in 0:n
        # binomial expansion
        b = CB(1)
        for j in 0:i
            out[j+1] += c[i+1]*b*y0^(i-j)
            b = b*(i-j)/(j+1)
        end
    end
    out
end
function Psi_series(y0::CB)                          # Phi_L(y0+v) as series in v, length M+1
    a = shift_poly(PLn_c, y0); b = shift_poly(PLd_c, y0)
    A = zeros(CB, M+1); B = zeros(CB, M+1)
    for i in 1:min(length(a), M+1); A[i] = a[i]; end
    for i in 1:min(length(b), M+1); B[i] = b[i]; end
    smul(A, sinvunit(B))
end

# =========================== (a) Delta side: psi(s) ======================================
abc_params(a,b,c) = (QR(1,2)*(1+QR(1,a)-QR(1,b)-QR(1,c)), QR(1,2)*(1+QR(1,a)-QR(1,b)+QR(1,c)), 1+QR(1,a))
poch(x::QR,n::Int) = (p = QR(1); for i in 0:n-1; p *= (x+i); end; p)
Fco(A,B,C,K) = [poch(A,n)*poch(B,n)/(poch(C,n)*QR(factorial(big(n)))) for n in 0:K]
function sdivQ(u,v,K); q = zeros(QR,K+1); for n in 0:K; s = u[n+1]; for j in 1:n; s -= v[j+1]*q[n-j+1]; end; q[n+1] = s/v[1]; end; q; end

const A_ORD = 3
function psihat_series(a, b, c)
    A, B, C = abc_params(a, b, c)
    K = div(M, a) + 1
    G = sdivQ(Fco(A,B,C,K), Fco(1+A-C, 1+B-C, 2-C, K), K)
    ph = zeros(CB, M+1)
    for n in 0:K
        e = a*n + 1
        e <= M && (ph[e+1] = CB(BF(numerator(G[n+1]))/BF(denominator(G[n+1]))))
    end
    ph, (A,B,C)
end

const PI_BF = BF(pi)
function kite_mu(a,b,c)
    Ae, Be, Ce = PI_BF/a, PI_BF/b, PI_BF/c
    l = (cos(Ae)*cos(Be)+cos(Ce))/(sin(Ae)*sin(Be)); l + sqrt(l^2-1)
end
RRb = ArbField(600)
arbq(q::QR) = RRb(numerator(q))//RRb(denominator(q))
function kappa_of(a,b,c)
    A,B,C = abc_params(a,b,c); mu = kite_mu(a,b,c); wb = (mu-1)/(mu+1)
    wb*BF(gamma(arbq(2-C))*gamma(arbq(C-A))*gamma(arbq(C-B)) /
         (gamma(arbq(1-A))*gamma(arbq(1-B))*gamma(arbq(C))))
end

# =========================== (b) Gamma side: x(w) ========================================
gam = JSON3.read(read(joinpath(HERE, "pilot1_ben5_gamma_out.json"), String))
const RHO = BF(String(gam.rho))
function xseries(N::Int)                 # x(w) = f2/f1 as a series in w, truncated to M
    p = gam.per_N[Symbol(string(N))]
    bt = [[CB(BF(String(p.btilde_re[i][n])), BF(String(p.btilde_im[i][n]))) for n in 1:min(N+1, M+1)] for i in 1:2]
    b  = [[bt[i][n+1]/RHO^n for n in 0:min(N, M)] for i in 1:2]
    f  = [zeros(CB, M+1) for _ in 1:2]
    for i in 1:2, n in 0:min(N, M); f[i][n+1] = b[i][n+1]; end
    smul(f[2], sinvunit(f[1]))
end

# =========================== the G-5 branch scan =========================================
function branch_scan(Xs::Vector{CB}; label = "")
    res = []
    for (ri, y0) in enumerate(qroots)
        Psi = Psi_series(y0)
        B3, B4 = Psi[4], Psi[5]
        @assert abs(Psi[1]) < 1e-40 && abs(Psi[2]) < 1e-40 && abs(Psi[3]) < 1e-40
        X1 = Xs[2]
        a1cube = 1/(B3*X1^3)
        for br in 0:2
            a1 = a1cube^(BF(1)/3) * exp(CB(0,1)*2*BF(pi)*br/3)
            # v(s) = a1 X /(1 + e X); s^4 coefficient is affine in e -> solve exactly
            function coefs(e)
                den = zeros(CB, M+1); den[1] = 1
                for i in 0:M; den[i+1] += e*Xs[i+1]; end
                v = smul(Xs, sinvunit(den)); v = a1 .* v
                scompose(Psi, v)
            end
            c0 = coefs(CB(0)); c1 = coefs(CB(1))
            e = -c0[5]/(c1[5]-c0[5])
            cc = coefs(e)
            tgtv = zeros(CB, M+1); tgtv[4] = 1
            resid = [abs(cc[j+1] - tgtv[j+1]) for j in 0:M]
            scale = maximum(abs(cc[j+1]) for j in 0:M)
            push!(res, (ri = ri, br = br, y0 = y0, a1 = a1, e = e,
                        r5_20 = maximum(resid[6:21]), rmax = maximum(resid[6:end]),
                        scale = scale, resid = resid))
        end
    end
    sort!(res, by = t -> t.r5_20)
    println("\n=== G-5 branch scan ", label, " (3 roots Y_0 x 3 cube roots a1; a1,e fixed by s^3,s^4) ===")
    for t in res
        @printf("  root#%d branch%d : max|resid| s^5..s^20 = %.6e    s^5..s^%d = %.6e\n",
                t.ri, t.br, Float64(t.r5_20), M, Float64(t.rmax))
    end
    res
end

println("\n########## MAIN RUN : adopted (a,b,c) = (3,7,2), kappa from KMSV (4.13) ##########")
psihat_main, ABC_main = psihat_series(3, 7, 2)
const KAPPA = kappa_of(3, 7, 2)
@printf("A,B,C = %s, %s, %s ; kappa = %.40f\n", string(ABC_main[1]), string(ABC_main[2]), string(ABC_main[3]), KAPPA)
psi_main = KAPPA .* psihat_main

NG = 105
Xw = xseries(NG)
@printf("x(w) = f2/f1 : x_1 = %.30f%+.30fi   x_2 = %.20f%+.20fi\n", real(Xw[2]), imag(Xw[2]), real(Xw[3]), imag(Xw[3]))
Xs_main = scompose(Xw, psi_main)
@printf("X(s) = x(psi(s)) : X_1 = %.30f  (should be kappa = %.30f)\n", real(Xs_main[2]), KAPPA)

res_main = branch_scan(Xs_main; label = "[MAIN]")
best = res_main[1]

println("\n=== [G5-a] existence / [G5-b] uniqueness ===")
@printf("  best branch  : root#%d branch%d   residual(s^5..s^20) = %.6e\n", best.ri, best.br, Float64(best.r5_20))
@printf("  runner-up    : root#%d branch%d   residual(s^5..s^20) = %.6e\n", res_main[2].ri, res_main[2].br, Float64(res_main[2].r5_20))
@printf("  separation   : %.3e orders of magnitude\n", Float64(log10(res_main[2].r5_20/best.r5_20)))
@printf("  Y_0  = %.35f %+.35f i\n", real(best.y0), imag(best.y0))
@printf("  a1   = %.35f %+.35f i\n", real(best.a1), imag(best.a1))
@printf("  e    = %.35f %+.35f i\n", real(best.e), imag(best.e))
println("  residual by order j (|[s^j] Phi_L(m(X(s))) - delta_{j,3}|):")
for j in vcat(3:12, 15:5:M); @printf("     j=%2d : %.4e\n", j, Float64(best.resid[j+1])); end

# =========================== destructive controls ========================================
println("\n########## DESTRUCTIVE CONTROLS ##########")
ctrl = Dict{String,Any}()
# --- first, a POSITIVE cross-check that is not a mutant: kappa is INDEPENDENT of the
# b<->c ordering, because the target Mobius z -> z/(z-1) relating phi_(3,7,2) and phi_(3,2,7)
# has derivative -1 at 0.  Two completely different (mu, A, B, C) inputs, one number.
kappa_327 = kappa_of(3, 2, 7)
@printf("[kappa identity] kappa(3,7,2) = %.45f\n", KAPPA)
@printf("                 kappa(3,2,7) = %.45f   |diff| = %.3e\n", kappa_327, abs(KAPPA - kappa_327))
ctrl["kappa_ordering_identity_absdiff"] = Float64(abs(KAPPA - kappa_327))
# MU-K: ben3's PUBLISHED kappa literal (mu from the (3,7,2) kite mixed with (3,2,7) A,B,C)
const KAPPA_BEN3 = BF("0.2152671110929914788484743638669691293162329")
r = branch_scan(scompose(Xw, KAPPA_BEN3 .* psihat_main); label = "[MU-K: ben3 PUBLISHED kappa = 0.21526711...]")
ctrl["MU_K_ben3_published_kappa"] = Float64(r[1].r5_20)
# MU-P: ben3's (a,b,c) = (3,2,7) hypergeometric parameters (= a target relabelling in disguise)
psihat_b3, ABC_b3 = psihat_series(3, 2, 7)
r = branch_scan(scompose(Xw, kappa_327 .* psihat_b3); label = "[MU-P: (3,2,7) A,B,C -> phi/(phi-1), a target relabelling]")
ctrl["MU_P_327_params"] = Float64(r[1].r5_20)
# MU-S: kappa scale sensitivity
for eps in ("1.01", "1.000001", "1.000000001")
    r = branch_scan(scompose(Xw, (KAPPA*BF(eps)) .* psihat_main); label = "[MU-S: kappa * $eps]")
    ctrl["MU_S_kappa_x$(eps)"] = Float64(r[1].r5_20)
end
# MU-X: swap the Gamma-side basis roles (x := f1/f2 is not a normalised hauptmodul at p)
Xw_sw = smul([Xw[i] for i in 1:M+1] |> (v -> v), sinvunit(ones(CB, M+1)))  # placeholder, replaced below
begin
    p = gam.per_N[Symbol(string(NG))]
    bt = [[CB(BF(String(p.btilde_re[i][n])), BF(String(p.btilde_im[i][n]))) for n in 1:M+1] for i in 1:2]
    b  = [[bt[i][n+1]/RHO^n for n in 0:M] for i in 1:2]
    f  = [zeros(CB, M+1) for _ in 1:2]; for i in 1:2, n in 0:M; f[i][n+1] = b[i][n+1]; end
    # MU-B2: use f_2 alone as if it were the hauptmodul numerator against the WRONG partner:
    # x' := f_2/(f_1 + f_2)  (a legitimate Mobius of x, so this MUST still pass -> control on
    # the claim that the source Mobius freedom is genuinely absorbed by the m-search)
    global Xw_mob = smul(f[2], sinvunit(f[1] .+ f[2]))
end
r = branch_scan(scompose(Xw_mob, psi_main); label = "[MU-M: x -> f2/(f1+f2), a source Mobius: MUST STILL PASS]")
ctrl["MU_M_source_mobius_still_passes"] = Float64(r[1].r5_20)

# =========================== stability across the Gamma truncation N =====================
println("\n########## stability of the G-5 residual across the Gamma-side truncation N ##########")
stab = Dict{String,Any}()
for N in [45, 60, 75, 90, 105]
    rr = branch_scan(scompose(xseries(N), psi_main); label = "[N=$N]")
    stab[string(N)] = Dict("best_root" => rr[1].ri, "best_branch" => rr[1].br,
                           "resid_s5_s20" => Float64(rr[1].r5_20), "resid_s5_sM" => Float64(rr[1].rmax),
                           "runnerup_resid_s5_s20" => Float64(rr[2].r5_20))
end

open(joinpath(HERE, "pilot1_ben5_G5_out.json"), "w") do io
    JSON3.pretty(io, Dict(
      "M" => M, "prec_bits" => 512, "kappa" => string(KAPPA),
      "ABC" => [string(ABC_main[1]), string(ABC_main[2]), string(ABC_main[3])],
      "target_relabelling_hits" => hits, "target_relabelling_names" => sig_names[hits],
      "qroots" => [[string(real(z)), string(imag(z))] for z in qroots],
      "best" => Dict("root_index" => best.ri, "cuberoot_branch" => best.br,
                     "Y0_re" => string(real(best.y0)), "Y0_im" => string(imag(best.y0)),
                     "a1_re" => string(real(best.a1)), "a1_im" => string(imag(best.a1)),
                     "e_re" => string(real(best.e)),  "e_im"  => string(imag(best.e)),
                     "resid_s5_s20" => Float64(best.r5_20), "resid_s5_sM" => Float64(best.rmax)),
      "all_branches" => [Dict("root" => t.ri, "branch" => t.br,
                              "resid_s5_s20" => Float64(t.r5_20)) for t in res_main],
      "controls" => ctrl, "stability_over_N" => stab,
      "gamma_source" => "pilot1_ben5_gamma_out.json", "target_source" => String(tgt.source_file)))
end
println("\nwrote pilot1_ben5_G5_out.json ; DONE")
