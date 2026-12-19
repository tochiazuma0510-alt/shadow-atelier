# PILOT-1 ben4 -- L5 stage 3: the S_k(Gamma) numerical basis for the calibration target,
# at the minimal weight with dim = 2 (k = 12, see stage 2 / Riemann-Roch), in KMSV Sec.5's
# ECHELONIZED normalisation, plus [G-4-a] held-out automorphy residual vs truncation degree N.
include(joinpath(@__DIR__, "pilot1_ben4_L5_core.jl"))
include(joinpath(@__DIR__, "pilot1_ben4_L5_linalg.jl"))
using LinearAlgebra, Statistics

const P     = CB(0,1)
const RHO   = BF("0.56")
const KWT   = 12
const RAD_FIT  = BF[BF("0.55"), BF("0.50")]
const RAD_HOLD = BF[BF("0.53"), BF("0.45"), BF("0.35")]
const OFF_FIT  = BF("0.1379")
const OFF_HOLD = BF("0.4571")

pool = gamma_pool(6, 120, P)
R = Reduction(P, pool)

# ---- held-out sample points: radii and angular offset both disjoint from the fit set -----
function heldout_points(nper::Int)
    pts = CB[]
    for rr in RAD_HOLD, m in 0:nper-1
        push!(pts, rr*exp(CB(0,1)*2*PI_BF*(BF(m) + OFF_HOLD)/nper))
    end
    pts
end
const HOLD = heldout_points(19)

# relative automorphy defect of a truncated series at a held-out point (VW (9))
function defect(bt::Vector{CB}, w::CB, k::Int)
    z = zcoord(P, w)
    zr, gam, gamp, nit, conv, np = gamma_reduce(R, z)
    (gamp[1] == 1 && conv) || return nothing
    (maximum(abs.(gam - ID2)) < 1e-30 || maximum(abs.(gam + ID2)) < 1e-30) && return nothing
    wp  = wcoord(P, zr)
    lhs = evalfN(bt, wp, k, RHO)
    rhs = jfac(minv(gam), z)^k * evalfN(bt, w, k, RHO)
    abs(lhs - rhs)/max(abs(lhs), abs(rhs))
end

println("=== ben4 L5 stage 3 : k = ", KWT, ", rho = ", Float64(RHO), " ===")
println("fit radii ", Float64.(RAD_FIT), " offset ", Float64(OFF_FIT),
        " | held-out radii ", Float64.(RAD_HOLD), " offset ", Float64(OFF_HOLD),
        " (disjoint in BOTH radius and angle)")
println("held-out points: ", length(HOLD))

Ns = [30, 45, 60, 75, 90]
out = Dict{String,Any}(); coefstore = Dict{Int,Vector{Vector{CB}}}()
for N in Ns
    t0 = time()
    A, maxwp, ntriv, nbad = build_A(R, KWT, N, RHO, RAD_FIT, 1.7, OFF_FIT)
    piv, pn, Rm = rrqr(A)
    r, gap = rank_from_gap(pn)
    d = size(A,2) - r
    K = kernel_basis(A, piv, Rm, r, size(A,2))
    E, epiv = echelonise(K)
    bas = [Vector{CB}(E[i, :]) for i in 1:size(E,1)]
    coefstore[N] = bas
    defs = [Float64[] for _ in bas]
    for (bi, bt) in enumerate(bas)
        for w in HOLD
            v = defect(bt, w, KWT)
            v === nothing || push!(defs[bi], Float64(v))
        end
    end
    # Gamma-invariance of the hauptmodul candidate x = f_2/f_1 at held-out points
    xdev = Float64[]
    if length(bas) >= 2
        for w in HOLD
            z = zcoord(P, w); zr, gam, gamp, nit, conv, np = gamma_reduce(R, z)
            (gamp[1] == 1 && conv) || continue
            (maximum(abs.(gam - ID2)) < 1e-30) && continue
            wp0 = wcoord(P, zr)
            x1 = evalfN(bas[2], w,   KWT, RHO)/evalfN(bas[1], w,   KWT, RHO)
            x2 = evalfN(bas[2], wp0, KWT, RHO)/evalfN(bas[1], wp0, KWT, RHO)
            push!(xdev, Float64(abs(x1 - x2)/max(abs(x1), abs(x2))))
        end
    end
    @printf("N=%2d  rows=%3d  rank=%3d  dim=%d  gap=%.2e  echelon pivots (n) = %s  [%.0fs]\n",
            N, size(A,1), r, d, Float64(gap), string(epiv .- 1), time()-t0)
    for (bi, dv) in enumerate(defs)
        @printf("      f_%d  held-out automorphy defect : max %.3e   median %.3e   (%d pts)\n",
                bi, maximum(dv), median(dv), length(dv))
    end
    isempty(xdev) || @printf("      x = f_2/f_1 Gamma-invariance defect : max %.3e   median %.3e\n",
                             maximum(xdev), median(xdev))
    @printf("      rho^(N+1) = %.3e   [VW (8) truncation scale]\n", Float64(RHO)^(N+1))
    out[string(N)] = Dict("rows" => size(A,1), "rank" => r, "dim" => d,
        "gap_ratio" => isinf(gap) ? -1.0 : Float64(gap),
        "echelon_pivots_n" => epiv .- 1,
        "heldout_defect_max" => [maximum(dv) for dv in defs],
        "heldout_defect_median" => [median(dv) for dv in defs],
        "heldout_npts" => [length(dv) for dv in defs],
        "x_invariance_max" => isempty(xdev) ? -1.0 : maximum(xdev),
        "rho_pow_Np1" => Float64(RHO)^(N+1))
end

# ---- [G-4-d] low-order coefficient stability across N -----------------------------------
println("\n=== [G-4-d] low-order coefficient stability across N (echelon basis, rescaled btilde) ===")
stab = Dict{String,Any}()
for bi in 1:2
    println("  basis element f_", bi, ":")
    for i in 2:length(Ns)
        a = coefstore[Ns[i-1]][bi]; b = coefstore[Ns[i]][bi]
        m = min(8, length(a), length(b))
        e = maximum(Float64(abs(a[j] - b[j])) for j in 1:m)
        @printf("    max_{n<%d} |btilde_n(N=%d) - btilde_n(N=%d)| = %.3e\n", m, Ns[i-1], Ns[i], e)
        stab["f$(bi)_N$(Ns[i-1])_vs_N$(Ns[i])"] = e
    end
end

# ---- the deliverable: echelon basis at the largest N ------------------------------------
Nbest = Ns[end]
println("\n=== echelonized basis of S_", KWT, "(Gamma) at N = ", Nbest,
        "  (b_n = btilde_n / rho^n, f(z) = (1-w)^k sum b_n w^n, w = (z-i)/(z+i)) ===")
for bi in 1:2
    println("  f_", bi, " : btilde_0..5 = ")
    for n in 0:5
        c = coefstore[Nbest][bi][n+1]
        @printf("     n=%d  % .30f  %+.30f i\n", n, real(c), imag(c))
    end
end

open(joinpath(@__DIR__, "pilot1_ben4_L5_basis_out.json"), "w") do io
    JSON3.pretty(io, Dict("k" => KWT, "rho" => Float64(RHO), "p" => "i",
        "per_N" => out, "coef_stability" => stab, "N_best" => Nbest,
        "basis_btilde_re" => [[string(real(coefstore[Nbest][bi][n+1])) for n in 0:11] for bi in 1:2],
        "basis_btilde_im" => [[string(imag(coefstore[Nbest][bi][n+1])) for n in 0:11] for bi in 1:2]))
end
println("\nwrote pilot1_ben4_L5_basis_out.json ; DONE")
