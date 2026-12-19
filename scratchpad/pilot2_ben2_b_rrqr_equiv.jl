# PILOT-2 ben2 / step B -- rrqr_fast must reproduce rrqr_ref (the PILOT-1/ben1 verbatim
# column-pivoted MGS) EXACTLY.  This is the licence to use the cheaper routine at production N.
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))

println("=== PILOT-2 ben2 / step B : rrqr_fast == rrqr_ref ===")
recs = Any[]
for (k,N) in ((2,100), (2,160), (6,120))
    pts = fit_points(N)
    A, maxwp, ntriv, nbad = build_A(pts, k, N)
    t0 = time(); pr, pnr, Rr = rrqr_ref(A);  tr = time()-t0
    t1 = time(); pf, pnf, Rf = rrqr_fast(A); tf = time()-t1
    same_piv = pr == pf
    dpn = maximum(BF[abs(pnr[i]-pnf[i])/pnr[i] for i in 1:min(length(pnr),length(pnf))])
    rr,gr = rank_from_gap(pnr); rf,gf = rank_from_gap(pnf)
    Kr = kernel_basis(A,pr,Rr,rr,size(A,2)); Er,epr = echelonise(Kr)
    Kf = kernel_basis(A,pf,Rf,rf,size(A,2)); Ef,epf = echelonise(Kf)
    dE = size(Er)==size(Ef) ? maximum(abs.(Er .- Ef)) : BF(-1)
    @printf("k=%d N=%3d rows=%3d : piv identical %s | max rel pivnorm diff %.3e | rank %d==%d %s | dim %d==%d | echelon pivots %s | max|dE| %.3e | ref %.2fs fast %.2fs speedup %.2fx\n",
            k, N, size(A,1), same_piv, Float64(dpn), rr, rf, rr==rf, size(A,2)-rr, size(A,2)-rf,
            (epr.-1)==(epf.-1), Float64(dE), tr, tf, tr/tf)
    push!(recs, Dict("k"=>k,"N"=>N,"rows"=>size(A,1),"piv_identical"=>same_piv,
        "max_rel_pivnorm_diff"=>Float64(dpn),"rank_ref"=>rr,"rank_fast"=>rf,
        "dim_ref"=>size(A,2)-rr,"dim_fast"=>size(A,2)-rf,
        "echelon_pivots_ref"=>epr.-1,"echelon_pivots_fast"=>epf.-1,
        "max_abs_echelon_diff"=>Float64(dE),"t_ref_s"=>tr,"t_fast_s"=>tf,"speedup"=>tr/tf))
end
allok = all(r["piv_identical"] && r["rank_ref"]==r["rank_fast"] &&
            r["max_rel_pivnorm_diff"] < 1e-60 && r["max_abs_echelon_diff"] < 1e-60 for r in recs)
println("\n[G4'-equiv] rrqr_fast is bit-level equivalent to rrqr_ref on all probes : ", allok)
open(joinpath(@__DIR__,"pilot2_ben2_b_rrqr_equiv_out.json"),"w") do io
    JSON3.pretty(io, Dict("schema"=>"pilot2-ben2-rrqr-equiv/v1","probes"=>recs,"all_equivalent"=>allok))
end
println("EXPORTED= scratchpad/pilot2_ben2_b_rrqr_equiv_out.json")
println("DONE")
