# PILOT-2 ben2 / step D -- L5' body at weight 2: the echelonised numerical basis of
# S_2(Gamma') (predicted dim = g = 4), [G4'-a] held-out automorphy residual vs N, and
# [G4'-d] low-order coefficient stability vs N.
#   usage: julia pilot2_ben2_d_basis.jl <N1> <N2> ...
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))

const KWT = 2
const NS  = [parse(Int,a) for a in ARGS]
const OUTJ = joinpath(@__DIR__,"pilot2_ben2_d_basis_out.json")

println("=== PILOT-2 ben2 / step D : S_2(Gamma') basis, N = ", NS, " ===")
println("predicted dim S_2 = g = ", dimSk(2))
println("fit shells |w|/rho = ", Float64.(FIT_FRAC), " offsets ", Float64.(OFF_FIT .+ FIT_DOFF))
println("held-out   |w|/rho = ", Float64(HOLD_FRAC), " offset ", Float64(OFF_HOLD),
        " , ", NHOLD, " points  (radius STRICTLY LARGER than every fit radius)")

HOLD = hold_points()
res = isfile(OUTJ) ? Dict{String,Any}(JSON3.read(read(OUTJ,String), Dict{String,Any})) : Dict{String,Any}()
haskey(res,"per_N") || (res["per_N"] = Dict{String,Any}())
coefstore = Dict{Int,Vector{Vector{CB}}}()

for N in NS
    t0 = time()
    pts = fit_points(N)
    d, r, gap, E, ep, nrows, ntriv, nbad, maxwp, pn = solve_basis(pts, KWT, N)
    bas = [Vector{CB}(E[i,:]) for i in 1:size(E,1)]
    coefstore[N] = bas
    defs = [Float64[] for _ in bas]
    for (bi,bt) in enumerate(bas), w in HOLD
        v = defect(bt, w, KWT); v === nothing || push!(defs[bi], Float64(v))
    end
    # Gamma'-invariance of the ratio f_2/f_1 (a meromorphic function on X) at held-out points
    xdev = Float64[]
    if length(bas) >= 2
        for w in HOLD
            z = zco(w); zr, gam, gamp, nit, conv, np = gamma_reduce(z)
            (gamp[1] == 1 && conv && !istriv(gam)) || continue
            wp0 = wco(zr)
            x1 = evalfN(bas[2],w,KWT)/evalfN(bas[1],w,KWT)
            x2 = evalfN(bas[2],wp0,KWT)/evalfN(bas[1],wp0,KWT)
            push!(xdev, Float64(abs(x1-x2)/max(abs(x1),abs(x2))))
        end
    end
    @printf("N=%3d rows=%3d (triv %3d) rank=%3d dim=%d pred=%d %s  gap=%.3e  echelon pivots n = %s  [%.0f s]\n",
            N, nrows, ntriv, r, d, dimSk(KWT), d==dimSk(KWT) ? "MATCH" : "*** MISMATCH ***",
            Float64(gap), string(ep), time()-t0)
    for (bi,dv) in enumerate(defs)
        isempty(dv) && continue
        @printf("      f_%d held-out automorphy defect : max %.3e  median %.3e  (%d pts)\n",
                bi, maximum(dv), median(dv), length(dv))
    end
    isempty(xdev) || @printf("      f_2/f_1 Gamma'-invariance defect : max %.3e  median %.3e\n",
                             maximum(xdev), median(xdev))
    @printf("      rho^(N+1) = %.3e   [VW (8) truncation scale]\n", Float64(RHO)^(N+1))
    res["per_N"][string(N)] = Dict("N"=>N,"rows"=>nrows,"trivial_dropped"=>ntriv,"bad"=>nbad,
        "rank"=>r,"dim"=>d,"dim_predicted"=>dimSk(KWT),"match"=>d==dimSk(KWT),
        "gap_ratio"=>isinf(gap) ? -1.0 : Float64(gap),
        "echelon_pivots_n"=>ep, "max_abs_wprime"=>Float64(maxwp),
        "heldout_defect_max"=>[isempty(dv) ? -1.0 : maximum(dv) for dv in defs],
        "heldout_defect_median"=>[isempty(dv) ? -1.0 : median(dv) for dv in defs],
        "heldout_npts"=>[length(dv) for dv in defs],
        "heldout_defect_max_overall"=>maximum([isempty(dv) ? -1.0 : maximum(dv) for dv in defs]; init=-1.0),
        "ratio_invariance_max"=>isempty(xdev) ? -1.0 : maximum(xdev),
        "rho_pow_Np1"=>Float64(RHO)^(N+1), "t_s"=>time()-t0)
end

# ---- [G4'-d] low-order coefficient stability across N -------------------------------------
NSOK = [N for N in NS if haskey(coefstore,N) && length(coefstore[N]) == dimSk(KWT)]
if length(NSOK) >= 2
    println("\n=== [G4'-d] low-order coefficient stability across N (echelon basis, rescaled btilde) ===")
    println("    (N values with the full predicted dimension only: ", NSOK, ")")
    stab = Dict{String,Any}()
    for bi in 1:dimSk(KWT)
        for i in 2:length(NSOK)
            a = coefstore[NSOK[i-1]][bi]; b = coefstore[NSOK[i]][bi]
            m = min(12, length(a), length(b))
            e = maximum(Float64(abs(a[jj]-b[jj])) for jj in 1:m)
            @printf("  f_%d : max_{n<%d} |btilde_n(N=%d) - btilde_n(N=%d)| = %.3e\n", bi, m, NSOK[i-1], NSOK[i], e)
            stab["f$(bi)_N$(NSOK[i-1])_vs_N$(NSOK[i])"] = e
        end
    end
    res["coef_stability"] = merge(get(res,"coef_stability",Dict{String,Any}()), stab)
    res["coef_stability_N_used"] = NSOK
end

Nb = isempty(NSOK) ? NS[end] : NSOK[end]
if haskey(coefstore, Nb)
    res["N_best"] = max(get(res,"N_best",0), Nb)
    if res["N_best"] == Nb
        res["basis_btilde_re"] = [[string(real(coefstore[Nb][bi][n+1])) for n in 0:15] for bi in 1:length(coefstore[Nb])]
        res["basis_btilde_im"] = [[string(imag(coefstore[Nb][bi][n+1])) for n in 0:15] for bi in 1:length(coefstore[Nb])]
    end
end
res["schema"] = "pilot2-ben2-basis/v1"; res["k"] = KWT; res["rho"] = string(RHO)
res["normalisation"] = "f(z) = (1-w)^k * sum_n b_n w^n ,  b_n = btilde_n / rho^n ,  w = (z-p)/(z-conj p) , p = z_a = i"
open(OUTJ,"w") do io; JSON3.pretty(io, res); end
println("\nEXPORTED= scratchpad/pilot2_ben2_d_basis_out.json")
println("DONE")
