# PILOT-2 ben2 / step F -- [G4'-f] destructive controls: the G-4' gates must not be vacuous.
#   MU-A'  : automorphy exponent j^k -> j^{-k}            (spec sec.4.6, inherited from PILOT-1)
#   MU-B'  : gamma -> gamma*delta_a, which is NOT in Gamma' (delta_a moves coset 1)
#   MU-4'  : fit ON the held-out points -> the [G4'-a] residual collapses by construction
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))

const NM = 160
println("=== PILOT-2 ben2 / step F : destructive controls, N = ", NM, " ===")
println("delta_a in Gamma' ?  sigma_a(1) = ", sigma_a[1], "  (Gamma' = stabiliser of coset 1, so delta_a is in Gamma' iff sigma_a(1)==1) -> ",
        sigma_a[1] == 1)

recs = Any[]
for k in (2, 6)
    pts = fit_points(NM)
    base = solve_basis(pts, k, NM)
    muA  = solve_basis(pts, k, NM; mut=:negk)
    muB  = solve_basis(pts, k, NM; mut=:notgamma)
    dpred = dimSk(k)
    @printf("k=%d  baseline dim=%2d (pred %2d, gap %.2e) | MU-A' [j^{-k}] dim=%2d (gap %.2e) | MU-B' [gamma*delta_a] dim=%2d (gap %.2e)\n",
            k, base[1], dpred, Float64(base[3]), muA[1], Float64(muA[3]), muB[1], Float64(muB[3]))
    push!(recs, Dict("k"=>k,"N"=>NM,"dim_baseline"=>base[1],"dim_predicted"=>dpred,
        "gap_baseline"=>isinf(base[3]) ? -1.0 : Float64(base[3]),
        "dim_MU_A"=>muA[1], "gap_MU_A"=>isinf(muA[3]) ? -1.0 : Float64(muA[3]),
        "dim_MU_B"=>muB[1], "gap_MU_B"=>isinf(muB[3]) ? -1.0 : Float64(muB[3]),
        "MU_A_destroys"=>muA[1] != dpred, "MU_B_destroys"=>muB[1] != dpred,
        "baseline_matches"=>base[1] == dpred))
end
destroyed = all(r["MU_A_destroys"] && r["MU_B_destroys"] && r["baseline_matches"] for r in recs)
println("[G4'-f] both mutations destroy the predicted dimension while the baseline reproduces it : ", destroyed)

# ---- MU-4' : fitting ON the held-out points ----------------------------------------------
println("\n=== MU-4' : what happens if the held-out points are mixed into the fit ===")
HOLD = hold_points()
k = 2
clean = solve_basis(fit_points(NM), k, NM)
dirty = solve_basis(vcat(fit_points(NM), HOLD), k, NM)
function maxdef(E, k)
    bas = [Vector{CB}(E[i,:]) for i in 1:size(E,1)]
    m = -1.0
    for bt in bas, w in HOLD
        v = defect(bt, w, k); v === nothing || (m = max(m, Float64(v)))
    end
    m
end
mc = maxdef(clean[4], k); md = maxdef(dirty[4], k)
@printf("  honest fit (held-out shell excluded) : dim=%d  max held-out defect = %.4e\n", clean[1], mc)
@printf("  MU-4' (held-out shell mixed in)      : dim=%d  max held-out defect = %.4e   ratio %.3e\n",
        dirty[1], md, md/mc)
println("  => the residual collapses when the test points are in the fit; this is exactly what the")
println("     radius/angle separation of step A prevents.  Separation is STRUCTURAL, not statistical:")
println("     the held-out radius 0.99950*rho is not equal to any fit radius as an exact BigFloat.")

open(joinpath(@__DIR__,"pilot2_ben2_f_controls_out.json"),"w") do io
    JSON3.pretty(io, Dict("schema"=>"pilot2-ben2-controls/v1","N"=>NM,
      "delta_a_in_Gamma_prime"=>(sigma_a[1]==1),
      "mutations"=>recs,"all_destroyed"=>destroyed,
      "MU4"=>Dict("dim_clean"=>clean[1],"dim_dirty"=>dirty[1],
                  "heldout_defect_clean"=>mc,"heldout_defect_dirty"=>md,
                  "collapse_ratio"=>md/mc)))
end
println("\nEXPORTED= scratchpad/pilot2_ben2_f_controls_out.json")
println("DONE")
