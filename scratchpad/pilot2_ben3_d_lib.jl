# PILOT-2 ben3 / CAL -- L5' shared library for Delta(7,7,7) / KMSV Example 5.27.
#
# spec = scratchpad/pilot2_spec_v1.md v1.1 (sha16 1ff1b9713d2d9207) sec.5 [CAL-a].
# ruling 1802 (ben3 dispatch).
#
# ben2's library (scratchpad/pilot2_ben2_lib.jl, sha16 18fe0cca160022af) transplanted onto
# the CAL core.  The VW row construction, the two rank detectors, rrqr_fast/ref, the kernel
# and echelon routines and the automorphy-defect statistic are ben2's code UNCHANGED.
# What changes: the core it includes, and the Riemann-Roch dimensions (genus 3, not 4).
#
# ** The SAMPLING DESIGN constants are ben2's frozen values, re-expressed as fractions of
#    OUR rho.  They were fixed before any CAL measurement.  The CAL band (inradius, rho] =
#    (0.8189169, 0.8955098] is slightly WIDER in relative terms than ben2's (ratio 0.9145
#    against 0.8846), so ben2's fractions all land inside it -- checked by an assert below. **
include(joinpath(@__DIR__, "pilot2_ben3_c_core.jl"))
using Printf, LinearAlgebra, Statistics, JSON3, Serialization, Random

const FIT_FRAC  = BF[BF("0.9980"), BF("0.9880"), BF("0.9600")]
const FIT_DOFF  = BF[BF("0.0000"), BF("0.0731"), BF("0.1493")]
const HOLD_FRAC = BF("0.99950")
const OFF_FIT   = BF("0.1379")
const OFF_HOLD  = BF("0.4571")
const MULT      = 1.25
const NHOLD     = 61

# FD inradius in the w-coordinate, from the 14 edge midpoints of the regular 14-gon
const RIN = let vs = fd_vertices()
    minimum(abs(wco((vs[i] + vs[mod1(i+1, 2*DEG)])/2)) for i in 1:2*DEG)
end
@assert all(f -> RHO*f > RIN, FIT_FRAC) "a fit shell fell inside the FD inradius"
@assert RHO*HOLD_FRAC > RIN

fit_radii()   = [RHO*f for f in FIT_FRAC]
hold_radius() = RHO*HOLD_FRAC

function fit_points(N::Int)
    pts = CB[]
    Q = ceil(Int, MULT*(N+1)/length(FIT_FRAC))
    for (s, rr) in enumerate(fit_radii())
        off = OFF_FIT + FIT_DOFF[s]
        for m in 0:Q-1
            push!(pts, rr*exp(CB(0,1)*2*PI_BF*(BF(m)+off)/Q))
        end
    end
    pts
end
hold_points() = [hold_radius()*exp(CB(0,1)*2*PI_BF*(BF(m)+OFF_HOLD)/NHOLD) for m in 0:NHOLD-1]

# ---------------------------------------------------------------------------------------
# Riemann-Roch on the quotient orbifold (ben2's derivation, genus of X now 3)
# ---------------------------------------------------------------------------------------
degLk(k::Int, gp::Int, es::Vector{Int}) =
    div(k,2)*(2*gp-2) + sum(Int[fld(div(k,2)*(e-1), e) for e in es]; init=0)
function dimMk(k::Int, gp::Int, es::Vector{Int})
    k == 0 && return 1
    d = degLk(k, gp, es)
    d < 0 && return 0
    d > 2*gp-2 && return d - gp + 1
    (k == 2 && isempty(es)) && return gp
    error("dimMk: special divisor outside the pre-registered cases (k=$k, g'=$gp, e=$es)")
end
const GX = 3                                   # genus of X = H/Gamma  ([CAL-a])
dimSk(k::Int) = dimMk(k, GX, Int[])            # 3, 6, 10, 14, 18, ... = 2(k-1) for even k>=4
const DELTA_ES = [NN, NN, NN]
dimMkDelta(k::Int) = dimMk(k, 0, DELTA_ES)     # 0,0,1,2,3 for k = 2,4,6,8,10

# ---------------------------------------------------------------------------------------
# VW relation rows  (Voight-Willis (11) + Remark 3.4 rescaling b_n = btilde_n / rho^n)
# ---------------------------------------------------------------------------------------
jfac(M,z) = M[2,1]*z + M[2,2]
istriv(gam) = maximum(abs.(gam - ID2)) < 1e-30 || maximum(abs.(gam + ID2)) < 1e-30

function vw_row(w::CB, k::Int, N::Int; mut::Symbol=:none)
    z = zco(w)
    zr, gam, gamp, nit, conv, np = gamma_reduce(z)
    (gamp[1] == 1 && conv) || return (CB[], false, BF(0), false)
    istriv(gam) && return (CB[], true, abs(wco(zr)), true)
    if mut == :notgamma
        gam = gam*delta_a
        zr  = mob(minv(delta_a), zr)
    end
    wp = wco(zr)
    g  = minv(gam)
    jk = mut == :negk ? jfac(g,z)^(-k) : jfac(g,z)^k
    c1 = (1-w)^k * jk
    c2 = (1-wp)^k
    row = Vector{CB}(undef, N+1)
    a = CB(1); b = CB(1); wr = w/RHO; wpr = wp/RHO
    for n in 0:N
        row[n+1] = c1*a - c2*b
        a *= wr; b *= wpr
    end
    (row, true, abs(wp), false)
end

function build_A(pts::Vector{CB}, k::Int, N::Int; mut::Symbol=:none)
    rows = Vector{Vector{CB}}(); maxwp = BF(0); ntriv = 0; nbad = 0
    for w in pts
        row, ok, awp, triv = vw_row(w, k, N; mut=mut)
        ok || (nbad += 1; continue)
        maxwp = max(maxwp, awp)
        triv && (ntriv += 1; continue)
        nr = sqrt(sum(abs2, row)); nr > 0 && push!(rows, row ./ nr)
    end
    A = Matrix{CB}(undef, length(rows), N+1)
    for (i,r) in enumerate(rows); A[i,:] = r; end
    (A, maxwp, ntriv, nbad)
end

const REFRESH = 25
function rrqr_fast(A::Matrix{CB}; progress::Bool=false)
    M, n = size(A); C = copy(A); Rm = zeros(CB, n, n)
    piv = Int[]; used = falses(n); pivnorms = BF[]
    nrm2 = BF[sum(abs2, @view C[:,j]) for j in 1:n]
    for step in 1:min(M,n)
        if (step-1) % REFRESH == 0
            for j in 1:n; used[j] || (nrm2[j] = sum(abs2, @view C[:,j])); end
        end
        jb = 0; nb = BF(-1)
        for j in 1:n
            used[j] && continue
            if nrm2[j] > nb; nb = nrm2[j]; jb = j; end
        end
        jb == 0 && break
        nbx = sqrt(sum(abs2, @view C[:,jb]))
        nbx <= 0 && break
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
        progress && step % 100 == 0 && @printf("    rrqr step %d/%d  pivnorm %.3e\n", step, min(M,n), Float64(nbx))
    end
    (piv, pivnorms, Rm)
end

# (D1) threshold detector -- PILOT-1 / ben2, reported but NOT used for the verdict
function rank_from_gap(pivnorms::Vector{BF}; tolrel = BF("1e-3"))
    n = length(pivnorms); tol = tolrel*pivnorms[1]; r = n
    for i in 1:n
        if pivnorms[i] < tol; r = i-1; break; end
    end
    gap = r < n ? pivnorms[r]/pivnorms[r+1] : BF(Inf)
    (r, gap)
end
# (D2) LARGEST-GAP detector -- ruling 1801/1802: the ONLY rank detector CAL may use
function rank_from_largest_gap(pivnorms::Vector{BF})
    n = length(pivnorms); n < 2 && return (n, BF(Inf), BF(0))
    ratios = BF[pivnorms[j]/pivnorms[j+1] for j in 1:n-1]
    jb = argmax(ratios)
    second = maximum(BF[ratios[j] for j in 1:n-1 if j != jb]; init=BF(0))
    (jb, ratios[jb], second)
end

function kernel_basis(A::Matrix{CB}, piv::Vector{Int}, Rm::Matrix{CB}, r::Int, n::Int)
    pv = piv[1:r]; free = setdiff(1:n, pv); K = zeros(CB, length(free), n)
    for (fi,c) in enumerate(free)
        al = zeros(CB, r)
        for i in r:-1:1
            s = Rm[i,c]
            for l in i+1:r; s -= Rm[i,pv[l]]*al[l]; end
            al[i] = s / Rm[i,pv[i]]
        end
        K[fi,c] = 1
        for l in 1:r; K[fi,pv[l]] = -al[l]; end
    end
    K
end

function echelonise(K::Matrix{CB})
    d, n = size(K); K = copy(K); piv = Int[]; row = 1
    for c in 1:n
        row > d && break
        bi = row; bv = abs(K[row,c])
        for i in row+1:d; if abs(K[i,c]) > bv; bv = abs(K[i,c]); bi = i; end; end
        bv < 1e-40 && continue
        K[[row,bi],:] = K[[bi,row],:]
        K[row,:] ./= K[row,c]
        for i in 1:d
            i == row && continue
            f = K[i,c]; f != 0 && (K[i,:] .-= f .* K[row,:])
        end
        push!(piv, c); row += 1
    end
    (K, piv)
end

"""value of the RESCALED series sum btilde_n (w/rho)^n  (the (1-w)^k factor is NOT applied)"""
evalS(bt::AbstractVector{CB}, w::CB) =
    (s = CB(0); a = CB(1); wr = w/RHO; for n in 1:length(bt); s += bt[n]*a; a *= wr; end; s)
evalfN(bt::AbstractVector{CB}, w::CB, k::Int) = (1-w)^k * evalS(bt, w)

"[G4'-a] relative automorphy defect of a truncated series at a held-out point (VW (9))"
function defect(bt::AbstractVector{CB}, w::CB, k::Int)
    z = zco(w)
    zr, gam, gamp, nit, conv, np = gamma_reduce(z)
    (gamp[1] == 1 && conv) || return nothing
    istriv(gam) && return nothing
    wp  = wco(zr)
    lhs = evalfN(bt, wp, k)
    rhs = jfac(minv(gam), z)^k * evalfN(bt, w, k)
    (abs(lhs - rhs), max(abs(lhs), abs(rhs)))
end

function solve_basis(pts::Vector{CB}, k::Int, N::Int; mut::Symbol=:none, progress::Bool=false)
    A, maxwp, ntriv, nbad = build_A(pts, k, N; mut=mut)
    piv, pn, Rm = rrqr_fast(A; progress=progress)
    r1, g1 = rank_from_gap(pn)
    r2, g2, ru = rank_from_largest_gap(pn)
    d = size(A,2) - r2
    E, ep = (d > 0) ? echelonise(kernel_basis(A, piv, Rm, r2, size(A,2))) : (Matrix{CB}(undef,0,0), Int[])
    (dim=d, rank=r2, gap=g2, runner=ru, dim_D1=size(A,2)-r1, gap_D1=g1,
     E=E, pivots=ep .- 1, rows=size(A,1), ntriv=ntriv, nbad=nbad, maxwp=maxwp, pivnorms=pn)
end

nothing
