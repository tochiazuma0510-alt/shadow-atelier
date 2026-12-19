# PILOT-1 ben4 -- L5 stage 1: sanity checks on the rebuilt engine, the Gamma-reduction,
# and measurement of the VW radius rho = max{|w| : w in F}.
include(joinpath(@__DIR__, "pilot1_ben4_L5_core.jl"))
using Random

println("=== ben4 L5 stage 1: engine re-derivation + Gamma-reduction + rho ===")
println("precision(BigFloat) = ", precision(BigFloat), " bits")

# ---- A. independent re-derivation cross-check of ben1's L1 (Arb) values ----------------
tr0 = real(delta_0[1,1] + delta_0[2,2])
tr1 = real(delta_1[1,1] + delta_1[2,2])
tri = real(delta_inf[1,1] + delta_inf[2,2])
@printf("trace(delta_0)   = %.45f   (2cos(pi/7))\n", tr0)
@printf("trace(delta_1)   = %.45f   (2cos(pi/2))\n", tr1)
@printf("trace(delta_inf) = %.45f   (2cos(pi/3))\n", tri)
e_tr = max(abs(tr0 - 2cos(PI_BF/7)), abs(tr1), abs(tri - 1))
@printf("max trace error vs 2cos(pi/n)          : %.3e\n", Float64(e_tr))
ben1_tr0 = BF("1.80193773580483825247220463901489010233183832426371430010712")
@printf("|trace(delta_0) - ben1 published value| : %.3e   [independent-arithmetic cross-check]\n",
        Float64(abs(tr0 - ben1_tr0)))
pw(M,n) = (R = M; for _ in 2:n; R = R*M; end; R)
pmid(M) = min(maximum(abs.(M - ID2)), maximum(abs.(M + ID2)))
@printf("|delta_0^7 -+I|=%.3e  |delta_1^2 -+I|=%.3e  |delta_inf^3 -+I|=%.3e  |di*d1*d0 -+I|=%.3e\n",
        Float64(pmid(pw(delta_0,7))), Float64(pmid(pw(delta_1,2))),
        Float64(pmid(pw(delta_inf,3))), Float64(pmid(delta_inf*delta_1*delta_0)))
@printf("kite:  t = %.30f   x = %.30f   y = %.30f\n", t_kite, x_kite, y_kite)
ben3_t = BF("1.8601771731238944749314097497601112818107876")
@printf("|t - ben3 mu_zb_over_i| = %.3e   [cross-check vs ben3 hypergeometric cert]\n",
        Float64(abs(t_kite - ben3_t)))

# ---- B. expansion point: Gamma_p = {1} is an EXACT integer fact ------------------------
# Stab_Delta(i) = <delta_inf> (order 3).  delta_inf^m in Gamma  <=>  sigma_inf^m fixes 1.
fix_inf  = [i for i in 1:9 if sigmainf[i] == i]
fix_inf2 = [i for i in 1:9 if compose9(sigmainf,sigmainf)[i] == i]
println("\n[Gamma_p = 1 for p = i]  fixed points of sigma_inf: ", fix_inf,
        "   of sigma_inf^2: ", fix_inf2,
        "   => Gamma cap Stab_Delta(i) trivial : ", isempty(fix_inf) && isempty(fix_inf2))
const P = CB(0,1)                     # expansion point p = i = z_a (the order-3 vertex)

# ---- C. Gamma element pool -------------------------------------------------------------
pool = gamma_pool(6, 120, P)
println("\nGamma pool: ", length(pool), " distinct nontrivial elements from words of length<=6")
println("  smallest 12 displacements |w(s.p)| : ",
        [round(Float64(abs(wcoord(P, mob(s[1], P)))), digits=6) for s in pool[1:min(12,length(pool))]])
R = Reduction(P, pool)

# ---- D. reduction: hard checks (gamma in Gamma exactly; gamma*zred == z; Im relation) ---
Random.seed!(20260829)
function rand_pt()
    r = BF(rand())*BF("0.93"); th = BF(rand())*2*PI_BF
    zcoord(P, r*exp(CB(0,1)*th))
end
pts = [rand_pt() for _ in 1:400]
function hardchecks(R, pts)
    maxw = BF(0); bad_perm = 0; max_recon = BF(0); max_imrel = BF(0); ntriv = 0; nconv = 0
    for z in pts
        zr, gam, gamp, nit, conv, np = gamma_reduce(R, z)
        conv || (nconv += 1)
        gamp[1] == 1 || (bad_perm += 1)
        max_recon = max(max_recon, abs(mob(gam, zr) - z))
        # Im(z) = Im(gam*zr) = Im(zr)/|j(gam^-1,z)|^2  <=>  |j|^2 Im(zr) = Im(z)  [VW (12)]
        jj = jfac(minv(gam), z)
        max_imrel = max(max_imrel, abs(abs2(jj)*imag(zr) - imag(z)))
        maxw = max(maxw, abs(wcoord(R.p, zr)))
        if maximum(abs.(gam - ID2)) < 1e-20 || maximum(abs.(gam + ID2)) < 1e-20; ntriv += 1; end
    end
    (maxw, bad_perm, max_recon, max_imrel, ntriv, nconv)
end
maxw, bad_perm, max_recon, max_imrel, ntriv, nconv = hardchecks(R, pts)
println("\n[reduction hard checks over 400 random points]")
println("  Delta-stage non-convergent          : ", nconv)
println("  rows with gamma NOT in Gamma (exact perm test) : ", bad_perm, "   <-- must be 0")
@printf("  max |gamma*zred - z|                : %.3e\n", Float64(max_recon))
@printf("  max ||j(gamma^-1,z)|^2 Im(zred) - Im(z)| : %.3e\n", Float64(max_imrel))
println("  points already reduced (gamma = +-I): ", ntriv, " / 400")
@printf("  rho_emp = max |w(zred)| over sample : %.20f\n", maxw)

# also the 9x4 kite vertices (a different, structural probe of the same quantity)
function vertmax(P)
    vmax = BF(0)
    for j in 1:9, v in KITE
        vv = mob(GMAT[j], v)
        imag(vv) > 0 && (vmax = max(vmax, abs(wcoord(P, vv))))
    end
    vmax
end
vmax = vertmax(P)
@printf("  max |w| over the 36 vertices g_j*KITE : %.20f  (structural cross-probe)\n", vmax)

# ---- E. Gamma-equivariance of the composite reduction (Gamma-level G3-c) ---------------
function equivtest(R, pts)
    neq = 0
    for (i, z) in enumerate(pts)
        zr1, = gamma_reduce(R, z)
        s = R.pool[1 + (i % length(R.pool))][1]
        zr2, = gamma_reduce(R, mob(s, z))
        abs(zr1 - zr2) < 1e-30 || (neq += 1)
    end
    neq
end
neq = equivtest(R, pts[1:60])
println("\n[Gamma-equivariance] reduce(z) != reduce(gamma.z) for ", neq, " / 60 test points")

rho = maxw
println("\n=== rho (empirical) = ", Float64(rho), " ===")
for eps in (1e-10, 1e-15, 1e-20, 1e-30)
    @printf("  eps=%.0e  =>  VW (8) N = ceil(log eps / log rho) = %d\n",
            eps, ceil(Int, log(eps)/log(Float64(rho))))
end

open(joinpath(@__DIR__, "pilot1_ben4_L5_setup_out.json"), "w") do io
    JSON3.pretty(io, Dict(
      "precision_bits" => precision(BigFloat),
      "p" => "i (= z_a, the order-3 vertex of the kite)",
      "Gamma_p_trivial" => isempty(fix_inf) && isempty(fix_inf2),
      "trace_delta0" => string(tr0),
      "trace_err_vs_2cospi7" => Float64(abs(tr0 - 2cos(PI_BF/7))),
      "trace_diff_vs_ben1_arb" => Float64(abs(tr0 - ben1_tr0)),
      "t_kite" => string(t_kite),
      "t_diff_vs_ben3" => Float64(abs(t_kite - ben3_t)),
      "pool_size" => length(pool),
      "bad_perm_rows" => bad_perm,
      "max_recon_err" => Float64(max_recon),
      "max_im_relation_err" => Float64(max_imrel),
      "rho_emp_400pts" => Float64(rho),
      "rho_vertices_36" => Float64(vmax),
      "equivariance_failures_of_60" => neq))
end
println("\nwrote pilot1_ben4_L5_setup_out.json ; DONE")
