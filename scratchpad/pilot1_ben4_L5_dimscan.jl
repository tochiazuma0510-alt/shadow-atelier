# PILOT-1 ben4 -- L5 stage 2 [G-4-c]: numerical kernel dimension of the VW automorphy
# relation matrix, for k = 4,6,...,20, against the Riemann-Roch prediction for the
# orbifold signature (g';e) = (0; 7,7,2) derived in ben3 (and re-derived here).
include(joinpath(@__DIR__, "pilot1_ben4_L5_core.jl"))
include(joinpath(@__DIR__, "pilot1_ben4_L5_linalg.jl"))
using LinearAlgebra

const P    = CB(0,1)
const RHO  = BF("0.56")                 # >= rho_emp 0.51828 (stage 1) and >= 0.55160 (vertex probe)
const NDEG = 40
const RADII = BF[BF("0.55"), BF("0.50")]

pool = gamma_pool(6, 120, P)
R = Reduction(P, pool)

# orbifold signature, re-derived here from the cycle types (integer arithmetic only)
cyc(p) = (seen=falses(9); out=Int[]; for i in 1:9; seen[i] && continue; l=0; j=i;
          while !seen[j]; seen[j]=true; j=p[j]; l+=1; end; push!(out,l); end; sort(out))
cone_orders = Int[]
for (p, e) in ((sigma0, 7), (sigma1, 2), (sigmainf, 3))
    for l in cyc(p); div(e, l) > 1 && push!(cone_orders, div(e, l)); end
end
sort!(cone_orders, rev=true)
# genus of X = H/Gamma from orbifold Euler characteristic
# area(H/Gamma) = 9*2pi(1-1/7-1/2-1/3) ;  = 2pi(2g'-2+sum(1-1/e))
sum_cone = sum(1 - 1//e for e in cone_orders)
gp = Int((9*(1 - 1//7 - 1//2 - 1//3) - sum_cone + 2)//2)
println("cycle types: sigma0=", cyc(sigma0), " sigma1=", cyc(sigma1), " sigmainf=", cyc(sigmainf))
println("cone orders of H/Gamma = ", cone_orders, "   genus g' = ", gp)
println("[note] ben3 cert states signature (0;7,7,2) -- reconfirmed: ", cone_orders == [7,7,2] && gp == 0)

ks = [4, 6, 8, 10, 12, 14, 16, 18, 20]
println("\nRiemann-Roch predictions  dim M_k(Gamma) for (g';e)=(", gp, ";", cone_orders, "):")
for k in ks; @printf("  k=%2d -> %d\n", k, dimMk(k, gp, cone_orders)); end
println("  [ben3 cert claimed dim S_4=1, S_6=1, S_8=2 -- see verdict below]")

println("\n=== G-4-c: numerical kernel dimension, N = ", NDEG, ", rho = ", Float64(RHO),
        ", radii = ", Float64.(RADII), " ===")
results = Dict{String,Any}()
for k in ks
    A, maxwp, ntriv, nbad = build_A(R, k, NDEG, RHO, RADII, 1.6, BF("0.1379"))
    piv, pn, Rm = rrqr(A)
    r, gapratio = rank_from_gap(pn)
    d = size(A,2) - r
    sv = svdvals(ComplexF64.(A))
    dpred = dimMk(k, gp, cone_orders)
    @printf("k=%2d  rows=%3d (triv %2d)  maxw'=%.4f  rank=%2d  dim_ker=%d  pred=%d  %s\n",
            k, size(A,1), ntriv, Float64(maxwp), r, d, dpred, d == dpred ? "MATCH" : "*** MISMATCH ***")
    @printf("      pivot-norm tail : %s\n",
            join([@sprintf("%.2e", Float64(x)) for x in pn[max(1,end-5):end]], "  "))
    @printf("      Float64 svdvals tail : %s   gap ratio at rank = %.3e\n",
            join([@sprintf("%.2e", x) for x in sv[max(1,end-5):end]], "  "),
            Float64(gapratio))
    results[string(k)] = Dict("rows" => size(A,1), "trivial_dropped" => ntriv,
        "max_absw_reduced" => Float64(maxwp), "rank" => r, "dim_kernel" => d,
        "dim_predicted" => dpred, "match" => d == dpred,
        "pivnorm_tail" => Float64.(pn[max(1,end-6):end]),
        "svdvals_tail" => sv[max(1,end-6):end], "gap_ratio" => isinf(gapratio) ? -1.0 : Float64(gapratio))
end

allmatch = all(results[string(k)]["match"] for k in ks)
println("\n[G-4-c] all ", length(ks), " weights match Riemann-Roch : ", allmatch)

open(joinpath(@__DIR__, "pilot1_ben4_L5_dimscan_out.json"), "w") do io
    JSON3.pretty(io, Dict("N" => NDEG, "rho" => Float64(RHO), "radii" => Float64.(RADII),
        "cone_orders" => cone_orders, "genus" => gp, "per_k" => results,
        "all_match" => allmatch))
end
println("wrote pilot1_ben4_L5_dimscan_out.json ; DONE")
