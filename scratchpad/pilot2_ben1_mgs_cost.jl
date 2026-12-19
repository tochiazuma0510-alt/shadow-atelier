# PILOT-2 ben1 -- cost harness for ben2's L5': measured wall-clock of (a) VW relation-row
# construction and (b) the modified-Gram-Schmidt / rank-revealing QR, at small N, with an
# empirical power-law extrapolation to the production N implied by the measured rho.
#
# spec = scratchpad/pilot2_spec_v1.md v1.1, ruling 1800; sec.7.4 (single runs of a few minutes),
# RAM budget 8 GB.
#
# ** SCOPE **: this file measures COST ONLY.  It does NOT interpret the kernel: no rank, no
# dimension, no basis is claimed or reported.  L5' is ben2's job (spec sec.6).
#
# VW machinery: Voight-Willis (arXiv:1205.0045) (1),(4),(9),(11) + Rmk 3.4 rescaling,
# transcribed from PILOT-1 scratchpad/pilot1_ben4_L5_linalg.jl (unchanged).

include(joinpath(@__DIR__, "pilot2_ben1_L4_core.jl"))
using Printf, LinearAlgebra, JSON3

println("=== PILOT-2 ben1 / MGS cost harness ===")
println("rho = ", RHO)
NofD(D) = Int(ceil(Float64(D*log(BF(10))/(-log(RHO)))))
const NPROD = [NofD(15), NofD(20), NofD(25), NofD(30)]
println("production N for D = 15/20/25/30 : ", NPROD)

jfac(M,z) = M[2,1]*z + M[2,2]

function vw_row(w::CB, k::Int, N::Int, rho::BF)
    z = zco(w)
    zr, gam, gamp, nit, conv, np = gamma_reduce(z)
    (gamp[1] == 1 && conv) || return (CB[], false, BF(0), false)
    triv = maximum(abs.(gam - ID2)) < 1e-30 || maximum(abs.(gam + ID2)) < 1e-30
    wp = wco(zr)
    g  = minv(gam)
    jk = jfac(g,z)^k
    c1 = (1-w)^k * jk
    c2 = (1-wp)^k
    row = Vector{CB}(undef, N+1)
    wr = w/rho; wpr = wp/rho
    a = CB(1); b = CB(1)
    for n in 0:N
        row[n+1] = c1*a - c2*b
        a *= wr; b *= wpr
    end
    (row, true, abs(wp), triv)
end

function build_A(k::Int, N::Int, radii::Vector{BF}, mult::Float64, offset::BF)
    rows = Vector{Vector{CB}}(); maxwp = BF(0); ntriv = 0; nbad = 0
    for rr in radii
        Q = ceil(Int, mult*(N+1)/length(radii))
        for m in 0:Q-1
            th = 2*PI_BF*(BF(m)+offset)/Q
            w  = rr*exp(CB(0,1)*th)
            row, ok, awp, triv = vw_row(w, k, N, RHO)
            ok || (nbad += 1; continue)
            maxwp = max(maxwp, awp)
            if triv; ntriv += 1; continue; end
            nr = sqrt(sum(abs2, row)); nr > 0 && push!(rows, row ./ nr)
        end
    end
    A = Matrix{CB}(undef, length(rows), N+1)
    for (i,r) in enumerate(rows); A[i,:] = r; end
    (A, maxwp, ntriv, nbad)
end

# column-pivoted modified Gram-Schmidt (PILOT-1 ben4 rrqr, verbatim)
function rrqr(A::Matrix{CB})
    M, n = size(A); C = copy(A); Rm = zeros(CB, n, n)
    piv = Int[]; used = falses(n); pivnorms = BF[]; Q = Vector{Vector{CB}}()
    for _ in 1:min(M,n)
        jb = 0; nb = BF(-1)
        for j in 1:n
            used[j] && continue
            nj = sqrt(sum(abs2, @view C[:,j]))
            if nj > nb; nb = nj; jb = j; end
        end
        (jb == 0 || nb <= 0) && break
        push!(pivnorms, nb); used[jb] = true; push!(piv, jb)
        q = C[:,jb] ./ nb; push!(Q,q); i = length(Q)
        for j in 1:n
            c = sum(conj(q[m])*C[m,j] for m in 1:M)
            Rm[i,j] = c
            @views C[:,j] .-= c .* q
        end
    end
    (piv, pivnorms, Rm)
end

const KWT = 2                                   # weight 2 (S_2(Gamma'), dim 4) -- ben2's target
const RAD = BF[RHO*BF("0.98"), RHO*BF("0.90")]  # same relative placement as PILOT-1 (0.55,0.50 vs rho=0.56)
const OFF = BF("0.1379")
println("sample radii |w| = ", Float64.(RAD), "   (rho = ", Float64(RHO), ")")

# --- sampling geometry: which |w| circles actually produce NON-TRIVIAL relation rows? -------
# A sample point inside the FD gives the vacuous relation 0 = 0.  The FD is the regular 18-gon
# with inradius r_in and circumradius rho, so EVERY point with |w| < r_in is useless and the
# usable band is r_in < |w| <= rho.  Measured here (this is a ben2 design constraint).
println("
--- sampling geometry (ben2 design input) ---")
samgeo = Any[]
for frac in (BF("0.70"), BF("0.85"), BF("0.90"), BF("0.94"), BF("0.97"), BF("0.99"), BF("1.00"))
    rr = RHO*frac; ntr = 0; ntot = 240
    for m in 0:ntot-1
        th = 2*PI_BF*(BF(m)+OFF)/ntot
        r = gamma_reduce(zco(rr*exp(CB(0,1)*th)))
        (maximum(abs.(r[2]-ID2)) < 1e-30 || maximum(abs.(r[2]+ID2)) < 1e-30) && (ntr += 1)
    end
    @printf("  |w| = %.6f (= %.2f rho) : trivial rows %5.1f %%  -> oversampling factor %.2f
",
            Float64(rr), Float64(frac), 100*ntr/ntot, ntot/max(ntot-ntr,1))
    push!(samgeo, Dict("abs_w"=>Float64(rr), "frac_of_rho"=>Float64(frac),
                       "trivial_pct"=>100*ntr/ntot, "oversample"=>ntot/max(ntot-ntr,1)))
end
println("  (FD is the regular 18-gon: inradius in w = 0.8294934 [boundary scan], circumradius = rho = ",
        Float64(RHO), ".  |w| < inradius => always trivial.)")

Ns = [60, 100, 160, 240, 320]
recs = Any[]
for N in Ns
    t0 = time(); A, maxwp, ntriv, nbad = build_A(KWT, N, RAD, 1.3, OFF); tb = time()-t0
    memMB = Base.summarysize(A)/2^20
    t1 = time(); piv, pn, Rm = rrqr(A); tq = time()-t1
    @printf("N=%3d rows=%3d cols=%3d | build %7.2f s (%6.1f ms/row) | MGS %8.2f s | A = %7.1f MB | maxwp %.6f triv %d bad %d\n",
            N, size(A,1), size(A,2), tb, 1000*tb/max(size(A,1),1), tq, memMB, Float64(maxwp), ntriv, nbad)
    push!(recs, Dict("N"=>N, "rows"=>size(A,1), "cols"=>size(A,2),
                     "t_build_s"=>tb, "t_mgs_s"=>tq, "A_MB"=>memMB,
                     "maxwp"=>Float64(maxwp), "ntriv"=>ntriv, "nbad"=>nbad))
end

# --- empirical power-law fits  T = c * N^alpha  (log-log least squares) ----------------------
function powfit(xs, ys)
    lx = log.(Float64.(xs)); ly = log.(Float64.(ys))
    n = length(xs); mx = sum(lx)/n; my = sum(ly)/n
    a = sum((lx.-mx).*(ly.-my))/sum((lx.-mx).^2)
    (a, exp(my - a*mx))
end
aB, cB = powfit([r["N"] for r in recs], [r["t_build_s"] for r in recs])
aQ, cQ = powfit([r["N"] for r in recs], [r["t_mgs_s"]   for r in recs])
aM, cM = powfit([r["N"] for r in recs], [r["A_MB"]      for r in recs])
@printf("\nfits:  t_build = %.3e * N^%.3f      t_MGS = %.3e * N^%.3f      mem(A) = %.3e * N^%.3f MB\n",
        cB, aB, cQ, aQ, cM, aM)
println("(theory: build ~ N^2, MGS ~ N^3, mem ~ N^2)")

println("\n--- extrapolation to production N (8 GB RAM, single-run budget, W1 threshold X = 3 h) ---")
extr = Any[]
for (D,N) in zip([15,20,25,30], NPROD)
    tb = cB*N^aB; tq = cQ*N^aQ; mm = cM*N^aM
    tot = tb + tq
    @printf("D=%2d  N=%4d :  build %7.1f s (%5.1f min)   MGS %8.1f s (%5.1f min)   total %5.2f h   A ~ %6.0f MB  (peak ~ %.1f GB with the MGS workspace)\n",
            D, N, tb, tb/60, tq, tq/60, tot/3600, mm, (2*mm + 2*cM*N^aM)/1024)
    push!(extr, Dict("D"=>D, "N"=>N, "t_build_s"=>tb, "t_mgs_s"=>tq,
                     "total_h"=>tot/3600, "A_MB"=>mm, "peak_GB_est"=>3*mm/1024))
end
# theory-slope (N^3) extrapolation as a sanity band
NR = recs[end]["N"]; TR = recs[end]["t_mgs_s"]
println("\ncube-law cross-check (MGS, anchored at the largest measured N):")
for (D,N) in zip([15,20,25,30], NPROD)
    @printf("  D=%2d N=%4d : t_MGS ~ %8.1f s (%.2f h)\n", D, N, TR*(N/NR)^3, TR*(N/NR)^3/3600)
end

open(joinpath(@__DIR__,"pilot2_ben1_mgs_cost_out.json"),"w") do io
    JSON3.pretty(io, Dict("schema"=>"pilot2-ben1-mgs-cost/v1",
        "scope"=>"cost only; kernel NOT interpreted (no rank/dimension claim)",
        "prec_bits"=>precision(BF), "weight_k"=>KWT,
        "rho"=>string(RHO), "radii"=>[string(r) for r in RAD],
        "measured"=>recs,
        "fit_build"=>Dict("c"=>cB,"alpha"=>aB),
        "fit_mgs"=>Dict("c"=>cQ,"alpha"=>aQ),
        "fit_mem"=>Dict("c"=>cM,"alpha"=>aM),
        "extrapolated"=>extr,
        "cube_law_mgs_h"=>Dict(string(N)=>TR*(N/NR)^3/3600 for N in NPROD),
        "sampling_geometry"=>samgeo))
end
println("\nEXPORTED= scratchpad/pilot2_ben1_mgs_cost_out.json")
println("DONE")
