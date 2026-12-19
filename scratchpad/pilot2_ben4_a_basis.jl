# PILOT-2 ben4 / step A -- re-run of ben2's certified L5' production, exporting the FULL
# echelon basis (ben2 exported only n = 0..19; L6' needs the whole vector to EVALUATE f_i).
#
# spec  = scratchpad/pilot2_spec_v1.md v1.1, sec.4.3 (L6')
# ruling 1803 (ben4 dispatch)
# input cert = search/certs/pilot2_ben2_L5_v1_20260829.json (fce9991ed60aaf77)
#
# This is scratchpad/pilot2_ben2_g_prod.jl with EXACTLY two changes:
#   (1) the state/output file names carry a ben4 prefix (so ben2's artefacts are untouched);
#   (2) the export writes all N+1 coefficients (and a .jls for exact reload), instead of 20.
# The arithmetic path (pilot2_ben2_lib.jl, unmodified) is byte-for-byte ben2's, so the first
# 20 coefficients MUST reproduce the ben2 cert exactly.  That reproduction is checked in
# step B and reported as a gate.
#
#   usage:  julia pilot2_ben4_a_basis.jl <tag> <k> <N> <budget_seconds>
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))

const TAG    = ARGS[1]
const KWT    = parse(Int, ARGS[2])
const NDEG   = parse(Int, ARGS[3])
const BUDGET = parse(Float64, ARGS[4])
const STATEF = joinpath(@__DIR__, "pilot2_ben4_state_$(TAG).jls")
const OUTJ   = joinpath(@__DIR__, "pilot2_ben4_a_basis_$(TAG)_out.json")
const OUTB   = joinpath(@__DIR__, "pilot2_ben4_a_basis_$(TAG).jls")

println("=== PILOT-2 ben4 / step A : basis tag=", TAG, " k=", KWT, " N=", NDEG,
        " budget=", BUDGET, " s ===")

if isfile(OUTB)
    println("ALREADY_DONE tag=", TAG); exit(0)
end

if !isfile(STATEF)
    println("[build] no checkpoint -> building the VW relation matrix")
    t0 = time()
    pts = fit_points(NDEG)
    A, maxwp, ntriv, nbad = build_A(pts, KWT, NDEG)
    tb = time()-t0
    M, n = size(A)
    @printf("[build] %d sample points -> %d rows x %d cols (trivial %d, bad %d) maxw'=%.7f  [%.1f s]\n",
            length(pts), M, n, ntriv, nbad, Float64(maxwp), tb)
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
        if step % 50 == 0
            @printf("    step %4d/%4d  pivnorm %.4e  [%.0f s]\n", step, min(M,n), Float64(nbx), time()-t0)
        end
        if time()-t0 > budget; break; end
    end
    (nsteps, time()-t0)
end

ns, el = run_steps!(st, BUDGET)
st[:t_mgs] += el; st[:ncalls] += 1
@printf("[mgs] %d steps this call (%.1f s)  ->  %d/%d done  total mgs %.1f s\n",
        ns, el, st[:step], min(st[:M],st[:n]), st[:t_mgs])

if st[:step] < min(st[:M], st[:n]) && !st[:done]
    ts = time(); serialize(STATEF, st)
    @printf("[checkpoint] written in %.1f s -- RE-INVOKE with the same tag to resume\n", time()-ts)
    println("RESUME_NEEDED step=", st[:step], "/", min(st[:M],st[:n]))
    exit(0)
end

# ---- finish ------------------------------------------------------------------------------
println("[finish] MGS complete -> rank, kernel, echelon basis")
piv = st[:piv]; pn = st[:pivnorms]; Rm = st[:Rm]; n = st[:n]
rT, gapT          = rank_from_gap(pn)
r, gapratio, gap2 = rank_from_largest_gap(pn)
d = n - r; s1 = pn[1]
tail_lvl = r < length(pn) ? pn[r+1]/s1 : BF(0)
@printf("  (D2) largest-gap rank %d/%d -> dim = %d  (RR prediction %d)  gap %.4e  runner-up %.4e\n",
        r, n, d, dimSk(st[:k]), Float64(gapratio), Float64(gap2))
@printf("  sigma_(r+1)/sigma_1 = %.4e   sigma_1/sigma_r = %.4e\n", Float64(tail_lvl), Float64(pn[r]/s1))

K = kernel_basis(Matrix{CB}(undef,0,0), piv, Rm, r, n)
E, ep = echelonise(K); ep = ep .- 1
bas = [Vector{CB}(E[i,:]) for i in 1:size(E,1)]
println("  echelon pivots n = ", ep)

HOLD = hold_points()
defs = [Float64[] for _ in bas]
for (bi,bt) in enumerate(bas), w in HOLD
    v = defect(bt, w, st[:k]); v === nothing || push!(defs[bi], Float64(v))
end
dmaxall = maximum([isempty(dv) ? -1.0 : maximum(dv) for dv in defs])
for (bi,dv) in enumerate(defs)
    @printf("  f_%-2d held-out defect max %.4e  median %.4e  (%d pts)\n",
            bi, maximum(dv), median(dv), length(dv))
end
@printf("  overall max held-out defect = %.4e  ->  attained D = %.2f digits\n", dmaxall, -log10(dmaxall))

serialize(OUTB, Dict(:bas=>bas, :pivots=>ep, :k=>st[:k], :N=>st[:N], :rho=>RHO,
                     :D=>-log10(dmaxall), :heldout_max=>dmaxall))
res = Dict("schema"=>"pilot2-ben4-basis/v1","tag"=>TAG,"k"=>st[:k],"N"=>st[:N],
  "rho"=>string(RHO),"prec_bits"=>precision(BF),
  "rows"=>st[:nrows],"cols"=>n,"rank"=>r,"dim"=>d,"dim_predicted"=>dimSk(st[:k]),
  "echelon_pivots_n"=>ep,
  "gap_ratio"=>Float64(gapratio),"runner_up_gap_ratio"=>Float64(gap2),
  "tail_level_over_s1"=>Float64(tail_lvl),"cond_s1_over_sr"=>Float64(pn[r]/s1),
  "heldout_defect_max"=>[maximum(dv) for dv in defs],
  "heldout_defect_median"=>[median(dv) for dv in defs],
  "heldout_defect_max_overall"=>dmaxall,"attained_D_digits"=>-log10(dmaxall),
  "basis_btilde_re"=>[[string(real(b[nn+1])) for nn in 0:st[:N]] for b in bas],
  "basis_btilde_im"=>[[string(imag(b[nn+1])) for nn in 0:st[:N]] for b in bas],
  "t_build_s"=>st[:t_build],"t_mgs_s"=>st[:t_mgs],"n_calls"=>st[:ncalls],
  "normalisation"=>"f(z) = (1-w)^k sum_n b_n w^n , b_n = btilde_n/rho^n , w=(z-p)/(z-conj p), p=z_a=i")
open(OUTJ,"w") do io; JSON3.pretty(io, res); end
rm(STATEF, force=true)
println("\nEXPORTED= ", OUTJ, "\nSERIALISED= ", OUTB, "\nDONE tag=", TAG)
