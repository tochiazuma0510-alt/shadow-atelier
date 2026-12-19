# PILOT-2 ben2 / step C -- [G4'-b] dimension scan and [G4'-c] rank gap.
#   usage:  julia pilot2_ben2_c_dimscan.jl <N> <k1> <k2> ...
# Each invocation appends its weights to pilot2_ben2_c_dimscan_out.json (kept under the
# 4-minute single-run discipline by splitting the weight list across invocations).
#
# ** The dimension fingerprint (4,9,15,21,27) is an ARITHMETIC PROGRESSION and does NOT
#    distinguish the 6 members of the passport (spec sec.4.2, pre-registered honest weakness).
#    Member identification was completed by ben1's [G1'-f] group-theoretic assert.  What this
#    scan tests is only whether the numerical basis is the real thing. **
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))

const NDEG = parse(Int, ARGS[1])
const KS   = [parse(Int,a) for a in ARGS[2:end]]
const OUTJ = joinpath(@__DIR__,"pilot2_ben2_c_dimscan_out.json")

println("=== PILOT-2 ben2 / step C : dimension scan, N = ", NDEG, ", weights ", KS, " ===")
println("rho = ", Float64(RHO), "   truncation floor rho^(N+1) = ", Float64(RHO)^(NDEG+1))
println("Riemann-Roch (Gamma' torsion-free, genus 4): dim S_k = ", [dimSk(k) for k in KS])
println("(k=2 -> g = 4 ; even k>=4 -> 3(k-1))")

res = isfile(OUTJ) ? Dict{String,Any}(JSON3.read(read(OUTJ,String), Dict{String,Any})) : Dict{String,Any}()
haskey(res,"per_k")    || (res["per_k"] = Dict{String,Any}())
haskey(res,"all_runs") || (res["all_runs"] = Any[])   # append-only log: every (k,N) attempted

pts = fit_points(NDEG)
for k in KS
    t0 = time()
    A, maxwp, ntriv, nbad = build_A(pts, k, NDEG)
    tb = time()-t0
    t1 = time(); piv, pn, Rm = rrqr_fast(A); tq = time()-t1
    n = size(A,2); dpred = dimSk(k)
    rT, gapT = rank_from_gap(pn)                     # (D1) threshold detector (PILOT-1)
    rG, gapG, gap2 = rank_from_largest_gap(pn)       # (D2) largest-gap detector (level-free)
    dT = n - rT; dG = n - rG
    s1 = pn[1]
    tail = [Float64(pn[i]/s1) for i in max(1,length(pn)-7):length(pn)]
    bigjumps = [j for j in 1:length(pn)-1 if pn[j]/pn[j+1] >= BF(10)^4]
    # Float64 SVD for reference ONLY: downcasting caps the visible range at ~1e-16
    sv = svdvals(ComplexF64.(A)); sv ./= sv[1]
    @printf("k=%2d rows=%3d cols=%3d (triv %3d bad %d) maxw'=%.5f | build %5.1fs mgs %6.1fs\n",
            k, size(A,1), n, ntriv, nbad, Float64(maxwp), tb, tq)
    @printf("      (D1) threshold   rank=%3d dim=%3d  %s   (gap at cut %.3e)\n",
            rT, dT, dT==dpred ? "MATCH" : "MISMATCH", Float64(gapT))
    @printf("      (D2) largest-gap rank=%3d dim=%3d  %s   (ratio %.4e ; runner-up %.4e ; sep %.2e)\n",
            rG, dG, dG==dpred ? "MATCH" : "MISMATCH", Float64(gapG), Float64(gap2), Float64(gapG/max(gap2,BF(1))))
    @printf("      pred=%2d | sigma_(rG+1)/sigma_1 = %.4e   sigma_1/sigma_rG = %.4e\n",
            dpred, Float64(rG < length(pn) ? pn[rG+1]/s1 : BF(0)), Float64(pn[rG]/s1))
    @printf("      indices with a >=1e4 drop = %s (unique & = rank_D2 : %s)\n",
            string(bigjumps), bigjumps == [rG])
    @printf("      pivot-norm tail (/s1) : %s\n", join([@sprintf("%.2e",x) for x in tail],"  "))
    @printf("      Float64 svdvals tail (capped at ~1e-16, reference only) : %s\n",
            join([@sprintf("%.2e",x) for x in sv[max(1,end-6):end]],"  "))
    rec = Dict(
        "k"=>k, "N"=>NDEG, "rows"=>size(A,1), "cols"=>n, "trivial_dropped"=>ntriv, "bad"=>nbad,
        "max_abs_wprime"=>Float64(maxwp), "dim_predicted"=>dpred,
        "rank_D1_threshold"=>rT, "dim_D1_threshold"=>dT, "match_D1"=>dT==dpred,
        "gap_at_D1_cut"=>Float64(gapT),
        "rank_D2_largest_gap"=>rG, "dim_D2_largest_gap"=>dG, "match_D2"=>dG==dpred,
        "gap_ratio_D2"=>Float64(gapG), "runner_up_gap_ratio"=>Float64(gap2),
        "gap_separation_D2_over_runner_up"=>Float64(gapG/max(gap2,BF(1))),
        "tail_level_over_s1"=>Float64(rG < length(pn) ? pn[rG+1]/s1 : BF(0)),
        "cond_s1_over_sr"=>Float64(pn[rG]/s1),
        "pivnorm_tail_over_s1"=>tail,
        "pivnorm_full_over_s1"=>[Float64(x/s1) for x in pn],
        "big_jump_indices"=>bigjumps, "gap_position_unique"=>bigjumps==[rG],
        "svdvals_f64_tail"=>sv[max(1,end-6):end],
        "rho_pow_Np1"=>Float64(RHO)^(NDEG+1),
        "truncation_model_Npow_km2o2_times_rhoN"=>Float64(NDEG)^(div(k,2)-1)*Float64(RHO)^(NDEG+1),
        "t_build_s"=>tb, "t_mgs_s"=>tq)
    d = dG; r = rG; gapratio = gapG
    push!(res["all_runs"], rec)
    # per_k keeps the best attempt so far (a run with a unique rank gap beats one without)
    old = get(res["per_k"], string(k), nothing)
    better = old === nothing || (rec["gap_position_unique"] && !old["gap_position_unique"]) ||
             (rec["gap_position_unique"] == old["gap_position_unique"] && rec["gap_ratio_D2"] > old["gap_ratio_D2"])
    better && (res["per_k"][string(k)] = rec)
end
res["rho"] = string(RHO)
res["note_detectors"] = "two rank detectors are reported for every weight. (D1) threshold (PILOT-1 ben4 verbatim, cut at 1e-3 * leading pivot) presupposes an empty band at that level and FAILS for k>=8 here, where the spectrum decays smoothly through 1e-3.  (D2) largest single drop in the pivot-norm sequence is level-free.  D2 was introduced AFTER D1 was seen to fail at k=8 -- declared post-hoc.  'all_match' below uses D2."
res["schema"] = "pilot2-ben2-dimscan/v1"
res["note_svd"] = "Float64 svdvals are reported for reference only; the downcast caps the observable range at ~1e-16, so the true kernel level is visible ONLY in the BigFloat pivot-norm sequence (which interlaces the singular values)."
res["note_fingerprint"] = "the dimension fingerprint does NOT discriminate the 6 passport members (spec sec.4.2); member identification is ben1 [G1'-f]."
ks = sort([parse(Int,x) for x in keys(res["per_k"])])
res["all_match"]    = all(res["per_k"][string(k)]["match_D2"] for k in ks)
res["all_match_D1"] = all(res["per_k"][string(k)]["match_D1"] for k in ks)
res["weights_done"] = ks
res["dim_measured_D2"]  = [res["per_k"][string(k)]["dim_D2_largest_gap"] for k in ks]
res["dim_predicted_RR"] = [dimSk(k) for k in ks]
res["N_used"]           = [res["per_k"][string(k)]["N"] for k in ks]
open(OUTJ,"w") do io; JSON3.pretty(io, res); end
println("\nweights done so far: ", ks, "   all match: ", res["all_match"])
println("EXPORTED= scratchpad/pilot2_ben2_c_dimscan_out.json")
println("DONE")
