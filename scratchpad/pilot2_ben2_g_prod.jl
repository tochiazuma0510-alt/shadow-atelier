# PILOT-2 ben2 / step G -- checkpointed production run of the VW kernel at the truncation
# degrees implied by ben1's measured rho:  D=15 -> N=538,  D=20 -> N=717.
#
#   usage:  julia pilot2_ben2_g_prod.jl <tag> <k> <N> <budget_seconds>
#
# Each invocation runs modified-Gram-Schmidt steps until the wall-clock budget is spent, then
# serialises the whole working state and exits (spec sec.7.4: background runs are killed
# without warning after 10-12 min, so a single invocation must stay well inside that).
# Re-invoke with the same <tag> to resume; the last invocation finishes and writes the JSON.
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))

const TAG    = ARGS[1]
const KWT    = parse(Int, ARGS[2])
const NDEG   = parse(Int, ARGS[3])
const BUDGET = parse(Float64, ARGS[4])
const STATEF = joinpath(@__DIR__, "pilot2_ben2_state_$(TAG).jls")
const OUTJ   = joinpath(@__DIR__, "pilot2_ben2_g_prod_$(TAG)_out.json")

println("=== PILOT-2 ben2 / step G : production tag=", TAG, " k=", KWT, " N=", NDEG,
        " budget=", BUDGET, " s ===")

if !isfile(STATEF)
    println("[build] no checkpoint -> building the VW relation matrix")
    t0 = time()
    pts = fit_points(NDEG)
    A, maxwp, ntriv, nbad = build_A(pts, KWT, NDEG)
    tb = time()-t0
    M, n = size(A)
    @printf("[build] %d sample points -> %d rows x %d cols (trivial %d, bad %d) maxw'=%.7f  [%.1f s, %.1f MB]\n",
            length(pts), M, n, ntriv, nbad, Float64(maxwp), tb, Base.summarysize(A)/2^20)
    st = Dict{Symbol,Any}(:C=>copy(A), :Rm=>zeros(CB,n,n), :piv=>Int[], :pivnorms=>BF[],
        :used=>falses(n), :nrm2=>BF[sum(abs2, @view A[:,j]) for j in 1:n], :step=>0,
        :M=>M, :n=>n, :k=>KWT, :N=>NDEG, :nrows=>M, :ntriv=>ntriv, :nbad=>nbad,
        :maxwp=>maxwp, :t_build=>tb, :t_mgs=>0.0, :ncalls=>0, :done=>false)
    serialize(STATEF, st)
    println("[build] checkpoint written (", round(filesize(STATEF)/2^20,digits=1), " MB)")
else
    st = deserialize(STATEF)
    println("[resume] step ", st[:step], "/", min(st[:M],st[:n]), "  t_mgs so far ",
            round(st[:t_mgs],digits=1), " s  (call #", st[:ncalls]+1, ")")
end

# ---- incremental modified Gram-Schmidt (identical arithmetic to rrqr_fast) -----------------
function run_steps!(st, budget::Float64)
    C = st[:C]; Rm = st[:Rm]; used = st[:used]; nrm2 = st[:nrm2]
    piv = st[:piv]; pivnorms = st[:pivnorms]; M = st[:M]; n = st[:n]
    t0 = time(); nsteps = 0
    while st[:step] < min(M,n)
        step = st[:step] + 1
        if (step-1) % REFRESH == 0
            for j in 1:n; used[j] || (nrm2[j] = sum(abs2, @view C[:,j])); end
        end
        jb = 0; nb = BF(-1)
        for j in 1:n
            used[j] && continue
            if nrm2[j] > nb; nb = nrm2[j]; jb = j; end
        end
        if jb == 0; st[:done] = true; break; end
        nbx = sqrt(sum(abs2, @view C[:,jb]))
        if nbx <= 0; st[:done] = true; break; end
        push!(pivnorms, nbx); used[jb] = true; push!(piv, jb)
        q = C[:,jb] ./ nbx
        Rm[step,jb] = nbx; C[:,jb] .= 0; nrm2[jb] = BF(0)
        for j in 1:n
            used[j] && continue
            c = zero(CB); @inbounds for m in 1:M; c += conj(q[m])*C[m,j]; end
            Rm[step,j] = c
            @views C[:,j] .-= c .* q
            nrm2[j] = max(nrm2[j] - abs2(c), BF(0))
        end
        st[:step] = step; nsteps += 1
        step % 50 == 0 && @printf("    step %4d/%4d  pivnorm %.4e  [%.0f s]\n",
                                  step, min(M,n), Float64(nbx), time()-t0)
        (time()-t0 > budget) && break
    end
    el = time()-t0
    st[:t_mgs] += el; st[:ncalls] += 1
    st[:step] >= min(M,n) && (st[:done] = true)
    (nsteps, el)
end

if !st[:done]
    nsteps, el = run_steps!(st, BUDGET)
    @printf("[mgs] %d steps this call (%.1f s)  ->  %d/%d done  total mgs %.1f s\n",
            nsteps, el, st[:step], min(st[:M],st[:n]), st[:t_mgs])
    if !st[:done]
        ts = time(); serialize(STATEF, st)
        @printf("[checkpoint] written in %.1f s (%.1f MB) -- RE-INVOKE with the same tag to resume\n",
                time()-ts, filesize(STATEF)/2^20)
        println("RESUME_NEEDED step=", st[:step], "/", min(st[:M],st[:n]))
        exit(0)
    end
end

# ---- finish -------------------------------------------------------------------------------
println("[finish] MGS complete -> rank, kernel, echelon basis, held-out residual")
piv = st[:piv]; pn = st[:pivnorms]; Rm = st[:Rm]; n = st[:n]
rT, gapT      = rank_from_gap(pn)                 # (D1) PILOT-1 threshold detector
r, gapratio, gap2 = rank_from_largest_gap(pn)     # (D2) level-free largest-gap detector
d = n - r; dT = n - rT
s1 = pn[1]
tail = [Float64(pn[i]/s1) for i in max(1,length(pn)-9):length(pn)]
tail_lvl = r < length(pn) ? pn[r+1]/s1 : BF(0)
bigjumps = [j for j in 1:length(pn)-1 if pn[j]/pn[j+1] >= BF(10)^4]
@printf("  (D1) threshold   rank %d/%d -> dim = %d  %s\n", rT, n, dT,
        dT==dimSk(st[:k]) ? "MATCH" : "MISMATCH")
@printf("  (D2) largest-gap rank %d/%d -> dim = %d  %s   (Riemann-Roch prediction %d)\n",
        r, n, d, d==dimSk(st[:k]) ? "MATCH" : "*** MISMATCH ***", dimSk(st[:k]))
@printf("  sigma_r/sigma_(r+1) = %.4e (runner-up %.4e, sep %.2e)   sigma_(r+1)/sigma_1 = %.4e   sigma_1/sigma_r = %.4e\n",
        Float64(gapratio), Float64(gap2), Float64(gapratio/max(gap2,BF(1))),
        Float64(tail_lvl), Float64(pn[r]/s1))
@printf("  gap-position uniqueness: >=1e4 drops at %s  (unique & = rank : %s)\n",
        string(bigjumps), bigjumps == [r])
@printf("  pivot-norm tail (/s1): %s\n", join([@sprintf("%.2e",x) for x in tail],"  "))

K = kernel_basis(Matrix{CB}(undef,0,0), piv, Rm, r, n)   # A is not used by kernel_basis
E, ep = echelonise(K); ep = ep .- 1
bas = [Vector{CB}(E[i,:]) for i in 1:size(E,1)]
println("  echelon pivots n = ", ep)

HOLD = hold_points()
defs = [Float64[] for _ in bas]
for (bi,bt) in enumerate(bas), w in HOLD
    v = defect(bt, w, st[:k]); v === nothing || push!(defs[bi], Float64(v))
end
for (bi,dv) in enumerate(defs)
    isempty(dv) && continue
    @printf("  f_%-2d held-out automorphy defect : max %.4e  median %.4e  (%d pts)\n",
            bi, maximum(dv), median(dv), length(dv))
end
dmaxall = maximum([isempty(dv) ? -1.0 : maximum(dv) for dv in defs])
@printf("  overall max held-out defect = %.4e  ->  attained precision D = %.2f decimal digits\n",
        dmaxall, -log10(dmaxall))
@printf("  rho^(N+1) = %.4e  (VW truncation scale)\n", Float64(RHO)^(st[:N]+1))

# ---- [G4'-e] lacunarity profile mod 9 (structural, no input) -------------------------------
println("\n  --- lacunarity profile mod 9 of each echelon basis vector ---")
lac = Any[]
for (bi,b) in enumerate(bas)
    prof = [maximum(Float64(abs(b[nn+1])) for nn in 0:st[:N] if nn % 9 == rr) for rr in 0:8]
    best = argmax(prof); others = maximum(prof[setdiff(1:9,best)])
    ratio = others/prof[best]
    @printf("  f_%-2d pivot n=%-3d : dominant class n = %d mod 9 (max %.3e) ; max over other classes %.3e ; ratio %.3e\n",
            bi, ep[bi], best-1, prof[best], others, ratio)
    push!(lac, Dict("i"=>bi,"pivot_n"=>ep[bi],"profile_mod9"=>prof,
                    "dominant_class"=>best-1,"other_max"=>others,"ratio_other_over_dominant"=>ratio))
end

res = Dict("schema"=>"pilot2-ben2-prod/v1","tag"=>TAG,"k"=>st[:k],"N"=>st[:N],
  "rho"=>string(RHO), "prec_bits"=>precision(BF),
  "rows"=>st[:nrows],"cols"=>n,"trivial_dropped"=>st[:ntriv],"bad"=>st[:nbad],
  "max_abs_wprime"=>Float64(st[:maxwp]),
  "rank"=>r,"dim"=>d,"dim_predicted"=>dimSk(st[:k]),"match"=>d==dimSk(st[:k]),
  "rank_D1_threshold"=>rT,"dim_D1_threshold"=>dT,"match_D1"=>dT==dimSk(st[:k]),
  "rank_D2_largest_gap"=>r,"dim_D2_largest_gap"=>d,"match_D2"=>d==dimSk(st[:k]),
  "gap_ratio"=>Float64(gapratio),"runner_up_gap_ratio"=>Float64(gap2),
  "gap_separation_D2_over_runner_up"=>Float64(gapratio/max(gap2,BF(1))),
  "tail_level_over_s1"=>Float64(tail_lvl),
  "cond_s1_over_sr"=>Float64(pn[r]/s1),
  "big_jump_indices"=>bigjumps,"gap_position_unique"=>bigjumps==[r],
  "pivnorm_tail_over_s1"=>tail,
  "pivnorm_full_over_s1"=>[Float64(x/s1) for x in pn],
  "echelon_pivots_n"=>ep,
  "heldout_defect_max"=>[isempty(dv) ? -1.0 : maximum(dv) for dv in defs],
  "heldout_defect_median"=>[isempty(dv) ? -1.0 : median(dv) for dv in defs],
  "heldout_npts"=>[length(dv) for dv in defs],
  "heldout_defect_max_overall"=>dmaxall,
  "attained_D_digits"=>-log10(dmaxall),
  "rho_pow_Np1"=>Float64(RHO)^(st[:N]+1),
  "lacunarity_mod9"=>lac,
  "basis_btilde_re"=>[[string(real(b[nn+1])) for nn in 0:19] for b in bas],
  "basis_btilde_im"=>[[string(imag(b[nn+1])) for nn in 0:19] for b in bas],
  "t_build_s"=>st[:t_build],"t_mgs_s"=>st[:t_mgs],"n_calls"=>st[:ncalls],
  "normalisation"=>"f(z) = (1-w)^k sum_n b_n w^n , b_n = btilde_n/rho^n , w=(z-p)/(z-conj p), p=z_a=i",
  "heldout_design"=>Dict("fit_frac_of_rho"=>Float64.(FIT_FRAC),
     "fit_angular_offsets"=>Float64.(OFF_FIT .+ FIT_DOFF),
     "hold_frac_of_rho"=>Float64(HOLD_FRAC),"hold_angular_offset"=>Float64(OFF_HOLD),
     "nhold"=>NHOLD,"mult"=>MULT))
open(OUTJ,"w") do io; JSON3.pretty(io, res); end
rm(STATEF, force=true)
println("\nEXPORTED= ", OUTJ)
println("DONE tag=", TAG)
