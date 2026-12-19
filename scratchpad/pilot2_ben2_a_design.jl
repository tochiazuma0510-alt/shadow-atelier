# PILOT-2 ben2 / step A -- the held-out sampling design, measured.  [G4'-a] structural part.
# This is the practical answer to ben1's U-B2 ("can a structurally separated held-out set be
# arranged inside the thin usable band (inradius, rho] ?").
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))

println("=== PILOT-2 ben2 / step A : held-out sampling design (answer to U-B2) ===")
println("rho          = ", RHO)
println("FD inradius  = ", RIN, "   (ben1 boundary scan)")
println("band         = (inradius, rho] ; inradius/rho = ", Float64(RIN/RHO))
println("prec bits    = ", precision(BF))

fr = fit_radii(); hr = hold_radius()
println("\nfit shells   |w| = ", [Float64(r) for r in fr], "   (= ", Float64.(FIT_FRAC), " * rho)")
println("held-out     |w| = ", Float64(hr), "   (= ", Float64(HOLD_FRAC), " * rho)")
@printf("all inside the band?  fit: %s   held-out: %s\n",
        all(RIN .< fr .<= RHO), RIN < hr <= RHO)
@printf("held-out radius strictly greater than every fit radius?  %s   (min gap in |w| = %.6e)\n",
        all(hr .> fr), Float64(hr - maximum(fr)))
@printf("radius sets disjoint as exact BigFloats?  %s\n", !any(hr .== fr))

# --- trivial-row fraction per shell (a point inside the FD gives the vacuous row 0 = 0) -----
println("\n--- trivial-row fraction per shell (measured, 360 directions each) ---")
shellstat = Any[]
for (nm, rr, off) in vcat([("fit$(s)", fr[s], OFF_FIT+FIT_DOFF[s]) for s in 1:length(fr)],
                          [("hold", hr, OFF_HOLD)])
    ntr = 0; ntot = 360; mx = BF(0)
    for m in 0:ntot-1
        w = rr*exp(CB(0,1)*2*PI_BF*(BF(m)+off)/ntot)
        zr, gam, gamp, nit, conv, np = gamma_reduce(zco(w))
        istriv(gam) ? (ntr += 1) : (mx = max(mx, abs(wco(zr))))
    end
    @printf("  %-5s |w| = %.7f (%.4f rho) : trivial %5.2f %%   oversample %.3f   max|w'| %.7f\n",
            nm, Float64(rr), Float64(rr/RHO), 100*ntr/ntot, ntot/max(ntot-ntr,1), Float64(mx))
    push!(shellstat, Dict("shell"=>nm, "abs_w"=>Float64(rr), "frac_of_rho"=>Float64(rr/RHO),
                          "trivial_pct"=>100*ntr/ntot, "max_abs_wprime"=>Float64(mx)))
end

# --- measured Gamma'-independence: held-out reduced points vs fit reduced points ------------
# A held-out relation that is a Gamma'-translate of a fit relation would not be an independent
# test.  Distinct |w| does NOT by itself rule this out (Gamma' does not preserve |w|), so we
# measure it: reduce both sets and take the minimum hyperbolic distance between the two clouds.
println("\n--- measured Gamma'-independence of the held-out set (N-independent) ---")
Nprobe = 240
FP = fit_points(Nprobe); HP = hold_points()
redpt(w) = (zr, gam, gamp, nit, conv, np) = gamma_reduce(zco(w))
function reduced_cloud(pts)
    out = CB[]
    for w in pts
        zr, gam, gamp, nit, conv, np = gamma_reduce(zco(w))
        (gamp[1] == 1 && conv && !istriv(gam)) || continue
        push!(out, wco(zr))
    end
    out
end
t0 = time()
RF = reduced_cloud(FP); RH = reduced_cloud(HP)
@printf("fit points %d -> %d non-trivial reduced ; held-out %d -> %d  [%.1f s]\n",
        length(FP), length(RF), length(HP), length(RH), time()-t0)
# hyperbolic distance in the disk model: d(w1,w2) = 2*atanh|(w1-w2)/(1-conj(w1)w2)|
hdist(a,b) = (u = abs((a-b)/(1-conj(a)*b)); u >= 1 ? BF(Inf) : 2*atanh(u))
function cross_min(RH, RF)
    md = BF(Inf); mw = BF(Inf)
    for a in RH, b in RF
        d = hdist(a,b); d < md && (md = d)
        u = abs(a-b);   u < mw && (mw = u)
    end
    (md, mw)
end
function self_min(RF)
    sd = BF(Inf)
    for i in 1:length(RF), j in i+1:length(RF)
        d = hdist(RF[i],RF[j]); d < sd && (sd = d)
    end
    sd
end
mind, minw = cross_min(RH, RF)
# for scale: the nearest-neighbour spacing inside the fit cloud itself
selfd = self_min(RF)
@printf("min hyperbolic distance  held-out(reduced) <-> fit(reduced) : %.6e\n", Float64(mind))
@printf("min hyperbolic distance  inside the fit cloud itself        : %.6e   (scale reference)\n", Float64(selfd))
@printf("min euclidean distance in w                                 : %.6e\n", Float64(minw))
sep_ok = mind > 1e-6
println("held-out cloud disjoint from the fit cloud (> 1e-6 apart) : ", sep_ok)

open(joinpath(@__DIR__,"pilot2_ben2_a_design_out.json"),"w") do io
    JSON3.pretty(io, Dict(
      "schema"=>"pilot2-ben2-design/v1",
      "rho"=>string(RHO), "inradius"=>string(RIN), "inradius_over_rho"=>Float64(RIN/RHO),
      "prec_bits"=>precision(BF),
      "fit_frac"=>Float64.(FIT_FRAC), "hold_frac"=>Float64(HOLD_FRAC),
      "fit_radii"=>Float64.(fr), "hold_radius"=>Float64(hr),
      "fit_angular_offsets"=>Float64.(OFF_FIT .+ FIT_DOFF), "hold_angular_offset"=>Float64(OFF_HOLD),
      "mult"=>MULT, "nhold"=>NHOLD,
      "all_shells_in_band"=>all(RIN .< fr .<= RHO) && RIN < hr <= RHO,
      "holdout_radius_strictly_largest"=>all(hr .> fr),
      "holdout_minus_max_fit_radius"=>Float64(hr - maximum(fr)),
      "shell_stats"=>shellstat,
      "gamma_independence"=>Dict(
         "N_probe"=>Nprobe, "n_fit_reduced"=>length(RF), "n_hold_reduced"=>length(RH),
         "min_hyp_dist_hold_to_fit"=>Float64(mind),
         "min_hyp_dist_within_fit"=>Float64(selfd),
         "min_euclid_dist_w"=>Float64(minw),
         "disjoint"=>sep_ok)))
end
println("\nEXPORTED= scratchpad/pilot2_ben2_a_design_out.json")
println("DONE")
