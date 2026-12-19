# PILOT-2 ben2 -- L5' shared library.
#
# spec = scratchpad/pilot2_spec_v1.md v1.1 (sha16 1ff1b9713d2d9207), sec.4.2 / sec.5 G-4'.
# ruling 1801 (ben2 dispatch): ben1's certified machine values OVERRIDE the spec's printed
# literals.  ben1 cert = search/certs/pilot2_ben1_hyperbolic_v1_20260829.json (0d6d590d5dda602f).
#
# Reuses ben1's certified reduction verbatim (pilot2_ben1_L4_core.jl: gamma_reduce).
# VW machinery (rows / rrqr / kernel / echelon / evalfN) transcribed from PILOT-1
# scratchpad/pilot1_ben4_L5_linalg.jl.
#
# ** EVERY constant in the "FROZEN SAMPLING DESIGN" block below was fixed before any
#    L5' measurement was made (spec sec.7.8 pre-registration discipline). **

include(joinpath(@__DIR__, "pilot2_ben1_L4_core.jl"))
using Printf, LinearAlgebra, Statistics, JSON3, Serialization

# ---------------------------------------------------------------------------------------
# FROZEN SAMPLING DESIGN  ([G4'-a] held-out construction; the practical answer to U-B2)
# ---------------------------------------------------------------------------------------
# ben1's constraint: a sample point with |w| below the FD inradius lies INSIDE the FD, so its
# relation row is vacuous (0 = 0).  Usable band = (inradius, rho] = (0.8294934, 0.9377554].
# The band is thin (inradius/rho = 0.884553), so PILOT-1's "widely separated radii" trick has
# to be re-engineered.  Separation is imposed on THREE coordinates at once:
#   (1) RADIUS  -- fit shells and the held-out shell are disjoint as exact BigFloat values,
#                  and the held-out radius is strictly LARGER than every fit radius, so the
#                  held-out test is an extrapolation to the hardest radius (largest truncation
#                  error ~ |w|^(N+1), closest to the FD boundary), not an interpolation.
#   (2) ANGLE   -- different rational offsets and different point counts per shell.
#   (3) Gamma'  -- measured: the minimum hyperbolic distance between a held-out REDUCED point
#                  and any fit REDUCED point (a held-out relation that is a Gamma'-translate of
#                  a fit relation would not be an independent test).  Reported, not assumed.
const RIN       = BF("0.8294933739891691288903530221432447433471679687500000000000000000000000000000079")
const FIT_FRAC  = BF[BF("0.9980"), BF("0.9880"), BF("0.9600")]
const FIT_DOFF  = BF[BF("0.0000"), BF("0.0731"), BF("0.1493")]
const HOLD_FRAC = BF("0.99950")
const OFF_FIT   = BF("0.1379")
const OFF_HOLD  = BF("0.4571")
const MULT      = 1.25          # sample points before trivial-row rejection, as a multiple of N+1
const NHOLD     = 61            # held-out points on the single held-out shell (prime)

fit_radii()  = [RHO*f for f in FIT_FRAC]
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
# dimension formulas (Riemann-Roch on the quotient orbifold) -- derived, not transcribed
# ---------------------------------------------------------------------------------------
# even k:  M_k = H^0(X, L_k),  deg L_k = (k/2)(2g'-2) + sum_i floor((k/2)(1 - 1/e_i))
"deg of the weight-k line bundle on the quotient orbifold"
degLk(k::Int, gp::Int, es::Vector{Int}) =
    div(k,2)*(2*gp-2) + sum(Int[fld(div(k,2)*(e-1), e) for e in es]; init=0)
function dimMk(k::Int, gp::Int, es::Vector{Int})
    k == 0 && return 1
    d = degLk(k, gp, es)
    d < 0 && return 0
    d > 2*gp-2 && return d - gp + 1        # non-special
    # special range: only k=2, es empty (L_k = K) occurs in this pilot
    (k == 2 && isempty(es)) && return gp
    error("dimMk: special divisor outside the pre-registered cases (k=$k, g'=$gp, e=$es)")
end
const GX = 4                                # genus of X = H/Gamma'  (ben1 [G1'-e])
dimSk(k::Int) = dimMk(k, GX, Int[])         # 4, 9, 15, 21, 27, ... = 3(k-1) for even k>=4
const DELTA_ES = [9,9,9]
dimMkDelta(k::Int) = dimMk(k, 0, DELTA_ES)  # 0,0,1,2,3,... for k=2,4,6,8,10

# ---------------------------------------------------------------------------------------
# VW relation rows  (Voight-Willis (11) + Remark 3.4 rescaling b_n = btilde_n / rho^n)
# ---------------------------------------------------------------------------------------
jfac(M,z) = M[2,1]*z + M[2,2]
istriv(gam) = maximum(abs.(gam - ID2)) < 1e-30 || maximum(abs.(gam + ID2)) < 1e-30

"""row for one sample point.  mut = :none | :negk (MU-A') | :notgamma (MU-B')"""
function vw_row(w::CB, k::Int, N::Int; mut::Symbol=:none)
    z = zco(w)
    zr, gam, gamp, nit, conv, np = gamma_reduce(z)
    (gamp[1] == 1 && conv) || return (CB[], false, BF(0), false)
    istriv(gam) && return (CB[], true, abs(wco(zr)), true)
    if mut == :notgamma                       # MU-B': push gamma out of Gamma' by delta_a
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

"""matrix of normalised relation rows over a given point set"""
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

# ---------------------------------------------------------------------------------------
# rank-revealing QR
# ---------------------------------------------------------------------------------------
# rrqr_ref : PILOT-1 ben4 / PILOT-2 ben1 column-pivoted modified Gram-Schmidt, VERBATIM.
function rrqr_ref(A::Matrix{CB})
    M, n = size(A); C = copy(A); Rm = zeros(CB, n, n)
    piv = Int[]; used = falses(n); pivnorms = BF[]; Q = Vector{Vector{CB}}()
    for _ in 1:min(M,n)
        jb = 0; nb = BF(-1)
        for j in 1:n
            used[j] && continue
            nj = sqrt(sum(abs2, @view C[:,j]))
            if nj > nb; nb = nj; jb = j; end
        end
        (jb == 0 || nb <= 0) && break
        push!(pivnorms, nb); used[jb] = true; push!(piv, jb)
        q = C[:,jb] ./ nb; push!(Q,q); i = length(Q)
        for j in 1:n
            c = sum(conj(q[m])*C[m,j] for m in 1:M)
            Rm[i,j] = c
            @views C[:,j] .-= c .* q
        end
    end
    (piv, pivnorms, Rm)
end

# rrqr_fast : identical output, ~3x cheaper.  Two exact optimisations:
#  (a) columns already chosen as pivots are exactly zero afterwards and never feed back into
#      any quantity kernel_basis() reads, so the inner loop skips them;
#  (b) column norms are downdated (||c||^2 -= |r|^2) and refreshed exactly every REFRESH steps;
#      the RECORDED pivot norm is always recomputed exactly, so pivnorms is exact regardless.
# Validated against rrqr_ref in pilot2_ben2_b_rrqr_equiv.jl (bit-level agreement required).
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
        nbx = sqrt(sum(abs2, @view C[:,jb]))          # EXACT recomputation of the recorded norm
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

# --- two rank detectors, both reported for every run --------------------------------------
# (D1) THRESHOLD detector, inherited verbatim from PILOT-1 ben4: cut where the pivot norm
#      first falls below tolrel * (leading pivot).  Presupposes an EMPTY BAND at that level.
"rank from the pivot-norm sequence by threshold; returns (rank, gap ratio at the cut)"
function rank_from_gap(pivnorms::Vector{BF}; tolrel = BF("1e-3"))
    n = length(pivnorms); tol = tolrel*pivnorms[1]; r = n
    for i in 1:n
        if pivnorms[i] < tol; r = i-1; break; end
    end
    gap = r < n ? pivnorms[r]/pivnorms[r+1] : BF(Inf)
    (r, gap)
end
# (D2) LARGEST-GAP detector, level-free: the rank is the index of the biggest single drop in
#      the pivot-norm sequence.  Introduced in ben2 AFTER (D1) was seen to fail at k >= 8,
#      where the spectrum decays smoothly through 1e-3 and only jumps much lower down.
#      Declared post-hoc; both detectors are reported side by side for every weight.
"rank from the largest single drop; returns (rank, that ratio, runner-up ratio)"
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

"reduced row echelon form in the natural column order n = 0,1,2,... (KMSV sec.5 echelon basis)"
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

evalfN(bt::Vector{CB}, w::CB, k::Int) =
    (s = CB(0); a = CB(1); wr = w/RHO; for n in 1:length(bt); s += bt[n]*a; a *= wr; end; (1-w)^k * s)

"[G4'-a] relative automorphy defect of a truncated series at a held-out point (VW (9))"
function defect(bt::Vector{CB}, w::CB, k::Int)
    z = zco(w)
    zr, gam, gamp, nit, conv, np = gamma_reduce(z)
    (gamp[1] == 1 && conv) || return nothing
    istriv(gam) && return nothing
    wp  = wco(zr)
    lhs = evalfN(bt, wp, k)
    rhs = jfac(minv(gam), z)^k * evalfN(bt, w, k)
    abs(lhs - rhs)/max(abs(lhs), abs(rhs))
end

"full pipeline: matrix -> rank -> kernel -> echelon basis"
function solve_basis(pts::Vector{CB}, k::Int, N::Int; mut::Symbol=:none, fast::Bool=true,
                     progress::Bool=false)
    A, maxwp, ntriv, nbad = build_A(pts, k, N; mut=mut)
    piv, pn, Rm = fast ? rrqr_fast(A; progress=progress) : rrqr_ref(A)
    r, gap = rank_from_gap(pn)
    d = size(A,2) - r
    if d <= 0
        return (d, r, gap, Matrix{CB}(undef,0,0), Int[], size(A,1), ntriv, nbad, maxwp, pn)
    end
    K = kernel_basis(A, piv, Rm, r, size(A,2))
    E, ep = echelonise(K)
    (d, r, gap, E, ep .- 1, size(A,1), ntriv, nbad, maxwp, pn)
end

nothing
