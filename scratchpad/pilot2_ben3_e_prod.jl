# PILOT-2 ben3 / CAL -- checkpointed production run of the VW kernel at weight 2.
#   usage:  julia pilot2_ben3_e_prod.jl <tag> <k> <N> <budget_seconds>
# ben2's step-G driver (scratchpad/pilot2_ben2_g_prod.jl, sha16 c8e760fdafa7ace8) with the
# CAL library swapped in; the incremental MGS arithmetic is unchanged, so a resumed run is
# bit-identical to an uninterrupted one.
include(joinpath(@__DIR__, "pilot2_ben3_d_lib.jl"))

const TAG    = ARGS[1]
const KWT    = parse(Int, ARGS[2])
const NDEG   = parse(Int, ARGS[3])
const BUDGET = parse(Float64, ARGS[4])
const STATEF = joinpath(@__DIR__, "pilot2_ben3_state_$(TAG).jls")
const OUTJ   = joinpath(@__DIR__, "pilot2_ben3_e_prod_$(TAG)_out.json")

println("=== PILOT-2 ben3 / CAL production tag=", TAG, " k=", KWT, " N=", NDEG,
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
        :maxwp=>maxwp, :t_build=>tb, :t_mgs=>0.0, :ncalls=>0, :done=>false, :A=>A)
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

# ---- finish: rank, kernel, echelon basis, held-out defect ------------------------------
A = st[:A]; piv = st[:piv]; pn = st[:pivnorms]; Rm = st[:Rm]; n = st[:n]
r1, g1 = rank_from_gap(pn)
r2, g2, ru = rank_from_largest_gap(pn)
dim2 = n - r2
@printf("[rank] D2 largest-gap: rank=%d dim=%d gap=%.6e runner-up=%.4f\n",
        r2, dim2, Float64(g2), Float64(ru))
@printf("[rank] D1 threshold  : rank=%d dim=%d gap=%.6e\n", r1, n-r1, Float64(g1))
K = kernel_basis(A, piv, Rm, r2, n)
E, ep = echelonise(K)
ep0 = ep .- 1
println("[echelon] pivots (machine output, not chosen by hand): ", ep0)

# held-out automorphy defect, absolute + globally scaled (ben2 U-C4: never use relative)
hp = hold_points()
sc_max = zeros(Float64, size(E,1)); rel_max = zeros(Float64, size(E,1))
sc_med = zeros(Float64, size(E,1))
setmax = zeros(BF, size(E,1))
for i in 1:size(E,1)
    bt = E[i,:]
    ds = Tuple{BF,BF}[]
    for w in hp
        d = defect(bt, w, st[:k]); d === nothing && continue
        push!(ds, d)
    end
    mset = maximum(x[2] for x in ds)
    setmax[i] = mset
    sc = [Float64(x[1]/mset) for x in ds]
    rl = [Float64(x[1]/x[2]) for x in ds]
    sc_max[i] = maximum(sc); sc_med[i] = sort(sc)[div(length(sc)+1,2)]; rel_max[i] = maximum(rl)
    @printf("  basis %d (pivot n=%d): scaled defect max %.3e median %.3e | relative max %.3e\n",
            i, ep0[i], sc_max[i], sc_med[i], rel_max[i])
end
D_att = -log10(maximum(sc_max))
@printf("[precision] attained D (globally scaled defect) = %.3f digits ; truncation scale rho^(N+1) = %.3e\n",
        D_att, Float64(RHO^(st[:N]+1)))

out = Dict{String,Any}(
  "tag"=>TAG, "k"=>st[:k], "N"=>st[:N], "rows"=>st[:nrows], "cols"=>n,
  "ntriv"=>st[:ntriv], "nbad"=>st[:nbad], "max_wprime"=>string(st[:maxwp]),
  "rank_D2"=>r2, "dim_D2"=>dim2, "gap_D2"=>Float64(g2), "runner_up_D2"=>Float64(ru),
  "rank_D1"=>r1, "dim_D1"=>n-r1, "gap_D1"=>Float64(g1),
  "echelon_pivots"=>ep0, "predicted_dim"=>dimSk(st[:k]),
  "heldout_scaled_max"=>sc_max, "heldout_scaled_median"=>sc_med, "heldout_relative_max"=>rel_max,
  "attained_D"=>D_att, "truncation_scale"=>Float64(RHO^(st[:N]+1)),
  "t_build"=>st[:t_build], "t_mgs"=>st[:t_mgs], "ncalls"=>st[:ncalls],
  "rho"=>string(RHO), "prec_bits"=>256,
  "basis_re"=>[[string(real(E[i,j])) for j in 1:size(E,2)] for i in 1:size(E,1)],
  "basis_im"=>[[string(imag(E[i,j])) for j in 1:size(E,2)] for i in 1:size(E,1)],
  "pivnorms_head"=>[Float64(x) for x in pn[1:min(12,end)]],
  "pivnorms_tail"=>[Float64(x) for x in pn[max(1,end-11):end]],
)
open(OUTJ,"w") do io; JSON3.pretty(io, out); end
println("wrote ", OUTJ)
rm(STATEF; force=true)
