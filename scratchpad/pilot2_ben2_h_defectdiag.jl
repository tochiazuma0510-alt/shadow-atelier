# PILOT-2 ben2 / step H -- diagnostic for the single inflated held-out RELATIVE defect seen
# on the lacunary basis vector f_7 of S_6(Gamma') at N=538 (max 6.1e-2 vs median 3.8e-12).
# Hypothesis: the relative defect |lhs-rhs|/max(|lhs|,|rhs|) is inflated wherever the form is
# near a ZERO, because the denominator collapses.  Test it by reporting, at every held-out
# point, both the relative defect and a GLOBALLY SCALED defect
#     |lhs-rhs| / max over the held-out set of max(|lhs|,|rhs|)
# which is immune to zeros of the form.
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))

const NDIAG = 300
println("=== PILOT-2 ben2 / step H : held-out defect diagnostic, N = ", NDIAG, " ===")
HOLD = hold_points()

"per-point (relative defect, |lhs|, |rhs|)"
function defect_full(bt::Vector{CB}, w::CB, k::Int)
    z = zco(w); zr, gam, gamp, nit, conv, np = gamma_reduce(z)
    (gamp[1] == 1 && conv) || return nothing
    istriv(gam) && return nothing
    wp = wco(zr)
    lhs = evalfN(bt, wp, k)
    rhs = jfac(minv(gam), z)^k * evalfN(bt, w, k)
    (abs(lhs-rhs)/max(abs(lhs),abs(rhs)), abs(lhs), abs(rhs), abs(lhs-rhs))
end

out = Any[]
for k in (2, 6)
    d, r, gap, E, ep, nrows, ntriv, nbad, maxwp, pn = solve_basis(fit_points(NDIAG), k, NDIAG)
    bas = [Vector{CB}(E[i,:]) for i in 1:size(E,1)]
    println("\n--- k = ", k, " : dim = ", d, " (pred ", dimSk(k), "), echelon pivots ", ep, " ---")
    for (bi,bt) in enumerate(bas)
        vals = [defect_full(bt,w,k) for w in HOLD]
        vals = [v for v in vals if v !== nothing]
        isempty(vals) && continue
        rel  = [Float64(v[1]) for v in vals]
        mag  = [Float64(max(v[2],v[3])) for v in vals]
        absd = [Float64(v[4]) for v in vals]
        scale = maximum(mag)
        scaled = absd ./ scale
        i = argmax(rel)
        lac = maximum(Float64(abs(bt[nn+1])) for nn in 0:NDIAG if nn % 9 != (ep[bi] % 9)) /
              maximum(Float64(abs(bt[nn+1])) for nn in 0:NDIAG if nn % 9 == (ep[bi] % 9))
        @printf("  f_%-2d pivot n=%-3d lac(mod9)=%.2e | rel: max %.3e med %.3e | SCALED: max %.3e med %.3e | at the rel-max point: max(|lhs|,|rhs|) = %.3e vs the set max %.3e (ratio %.2e)\n",
                bi, ep[bi], lac, maximum(rel), median(rel), maximum(scaled), median(scaled),
                mag[i], scale, mag[i]/scale)
        push!(out, Dict("k"=>k,"i"=>bi,"pivot_n"=>ep[bi],"lacunarity_mod9"=>lac,
            "rel_max"=>maximum(rel),"rel_median"=>median(rel),
            "scaled_max"=>maximum(scaled),"scaled_median"=>median(scaled),
            "magnitude_at_rel_max"=>mag[i],"magnitude_set_max"=>scale,
            "magnitude_ratio"=>mag[i]/scale))
    end
end
println("\n=> If the inflated RELATIVE maxima sit exactly where max(|lhs|,|rhs|) collapses,")
println("   the SCALED defect stays uniform and the inflation is a zero of the form, not a")
println("   failure of automorphy.")
open(joinpath(@__DIR__,"pilot2_ben2_h_defectdiag_out.json"),"w") do io
    JSON3.pretty(io, Dict("schema"=>"pilot2-ben2-defectdiag/v1","N"=>NDIAG,
      "rho_pow_Np1"=>Float64(RHO)^(NDIAG+1),"per_basis_vector"=>out))
end
println("EXPORTED= scratchpad/pilot2_ben2_h_defectdiag_out.json")
println("DONE")
