# PILOT-1 ben4 -- L5 core: Voight-Willis (arXiv:1205.0045) power-series machinery
# translated onto the ben1/ben2 engine conventions.
#
# SOURCE OF TRUTH for this file: Voight-Willis Sec.2-3, specifically
#   (1)  w(p;z) = (z-p)/(z-pbar),   z(p;w) = (pbar*w - p)/(w-1)
#   (4)  f(z) = (1-w)^k * sum_{n>=0} b_n w^n
#   (9)  (1-w')^k sum b_n (w')^n  =  j(g,z)^k (1-w)^k sum b_n w^n,  w' = g w, g in Gamma
#   (11) K^a_n(w) = j(g,z)^k (1-w)^k w^n - (1-w')^k (w')^n
#   Rmk 3.4  rescale b_n = rho^n btilde_n  <=>  multiply column n by rho^{-n}
#   (8)  N ~ log(eps)/log(rho)
#
# Everything is rebuilt from scratch in pure Julia Complex{BigFloat} (NOT Nemo/Arb):
# this doubles as an independent re-derivation of ben1's L1 generator matrices
# (their traces are cross-checked against ben1's published Arb values).

using Printf, LinearAlgebra, JSON3, Random

setprecision(BigFloat, 256)      # 256 bits ~ 77 decimal digits (spec floor: 150 bits)
const BF = BigFloat
const CB = Complex{BigFloat}

# ---------------- 2x2 PSL(2,R) helpers (entries stored as Complex{BigFloat}) -------------
kmat(th::BF)  = (c = cos(th/2); s = sin(th/2); CB[c s; -s c])
scalemat(y::BF) = (sy = sqrt(y); CB[sy 0; 0 1/sy])
function minv(M)
    d = M[1,1]*M[2,2] - M[1,2]*M[2,1]
    CB[M[2,2]/d  -M[1,2]/d; -M[2,1]/d  M[1,1]/d]
end
mob(M, z)  = (M[1,1]*z + M[1,2]) / (M[2,1]*z + M[2,2])
jfac(M, z) = M[2,1]*z + M[2,2]          # VW: j(g,z) = c z + d

# ---------------- L1: Delta(7,2,3) generators (ben1 variant (1,-1,1,-1)) -----------------
const PI_BF = BF(pi)
const a_ord, b_ord, c_ord = 7, 2, 3
const A0, A1, Ainf = PI_BF/a_ord, PI_BF/b_ord, PI_BF/c_ord

cosh_s0inf = (cos(A0)*cos(Ainf) + cos(A1)) / (sin(A0)*sin(Ainf))
cosh_s1inf = (cos(A1)*cos(Ainf) + cos(A0)) / (sin(A1)*sin(Ainf))
const y0 = exp(acosh(cosh_s0inf))
const y1 = exp(acosh(cosh_s1inf))

const ang_sign, e0v, e1v, einfv = 1, -1, 1, -1     # ben1 frozen variant
const G0 = scalemat(y0)
const G1 = kmat(BF(ang_sign)*PI_BF/c_ord) * scalemat(y1)
const delta_inf = kmat(BF(einfv)*2*PI_BF/c_ord)
const delta_0   = G0 * kmat(BF(e0v)*2*PI_BF/a_ord) * minv(G0)
const delta_1   = G1 * kmat(BF(e1v)*2*PI_BF/b_ord) * minv(G1)
const ID2 = CB[1 0; 0 1]

# ---------------- kite fundamental domain for Delta (ben2 / BelyiEngine triangle.m) ------
# engine labels (a,b,c)=(3,7,2): z_a = i (order 3 = our delta_inf), z_b = t*i (order 7),
# z_c = x+iy (order 2), z_c* = -x+iy the mirror vertex.
const a_eng, b_eng, c_eng = 3, 7, 2
let Ae = PI_BF/a_eng, Be = PI_BF/b_eng, Ce = PI_BF/c_eng
    global t_kite, x_kite, y_kite
    l = (cos(Ae)*cos(Be) + cos(Ce))/(sin(Ae)*sin(Be))
    t_kite = l + sqrt(l^2 - 1)
    cotA = cos(Ae)/sin(Ae); cotB = cos(Be)/sin(Be); cscA = 1/sin(Ae)
    x_kite = (t_kite^2 - 1)/(2*(cotA + t_kite*cotB))
    y_kite = sqrt(cscA^2 - (x_kite - cotA)^2)
end
const KITE = CB[ CB(0,1), CB(x_kite, y_kite), CB(0,1)*t_kite, CB(-x_kite, y_kite) ]
const W0   = sum(KITE)/4          # interior basepoint of the kite (ben2's heuristic center)

# ---------------- L2: coset permutations (GAP export, ben1 G1) ---------------------------
const _g1 = JSON3.read(read(joinpath(@__DIR__, "pilot1_g1_export.json"), String))
const sigma0   = Int.(_g1.lam1)     # order 7, cycle type 7.1.1
const sigma1   = Int.(_g1.lam2)     # order 2, cycle type 2.2.2.2.1
const sigmainf = Int.(_g1.lam3)     # order 3, cycle type 3.3.3
invperm9(p) = (q = similar(p); for i in 1:9; q[p[i]] = i; end; q)
compose9(p, q) = [q[p[i]] for i in 1:9]     # left_to_right: i^(pq) = (i^p)^q

# ---------------- L3: coset representatives g_j (BFS spanning tree, ben1) ---------------
function build_cosets()
    gmat = Vector{Matrix{CB}}(undef, 9)
    gper = Vector{Vector{Int}}(undef, 9)
    gmat[1] = ID2; gper[1] = collect(1:9)
    seen = falses(9); seen[1] = true
    gens = [(sigma0, delta_0), (sigma1, delta_1), (sigmainf, delta_inf)]
    q = [1]
    while !isempty(q)
        i = popfirst!(q)
        for (pm, mt) in gens
            j = pm[i]
            if !seen[j]
                seen[j] = true
                gmat[j] = gmat[i]*mt
                gper[j] = compose9(gper[i], pm)
                push!(q, j)
            end
        end
    end
    @assert all(seen)
    for j in 1:9; @assert gper[j][1] == j; end     # 1^{pi(g_j)} = j
    gmat, gper
end
const GMAT, GPER = build_cosets()

# ---------------- move set for the Delta-stage reduction --------------------------------
const MOVES = [ (delta_0,   sigma0,             "d0"  ), (minv(delta_0),   invperm9(sigma0),   "d0i" ),
                (delta_1,   sigma1,             "d1"  ), (minv(delta_1),   invperm9(sigma1),   "d1i" ),
                (delta_inf, sigmainf,           "di"  ), (minv(delta_inf), invperm9(sigmainf), "dii" ) ]

# monotone proxy for hyperbolic distance (avoids acosh branch issues)
hprox(z1, z2) = abs2(z1 - z2)/(2*imag(z1)*imag(z2))

# ---------------- Gamma element pool (short words whose permutation fixes coset 1) -------
function sig_key(M)
    # PSL: normalise the overall sign, then hash rounded Float64 entries
    v = [M[1,1], M[1,2], M[2,1], M[2,2]]
    k = findfirst(z -> abs(z) > 1e-12, v)
    s = sign(real(v[k]) == 0 ? imag(v[k]) : real(v[k]))
    Tuple(round.(Float64.(real.(v)) .* s, digits=10)) ,
    Tuple(round.(Float64.(imag.(v)) .* s, digits=10))
end

function gamma_pool(maxlen::Int, keep::Int, p::CB)
    found = Dict{Any, Tuple{Matrix{CB}, Vector{Int}, String}}()
    frontier = [(ID2, collect(1:9), "")]
    for _ in 1:maxlen
        nf = Vector{Tuple{Matrix{CB}, Vector{Int}, String}}()
        for (M, pr, wd) in frontier
            for (g, pg, nm) in MOVES
                M2 = M*g; p2 = compose9(pr, pg); w2 = wd*"."*nm
                push!(nf, (M2, p2, w2))
                if p2[1] == 1
                    k = sig_key(M2)
                    if !haskey(found, k) && !(abs(M2[1,1]-1) < 1e-20 && abs(M2[1,2]) < 1e-20 &&
                                              abs(M2[2,1]) < 1e-20 && abs(M2[2,2]-1) < 1e-20) &&
                                            !(abs(M2[1,1]+1) < 1e-20 && abs(M2[1,2]) < 1e-20 &&
                                              abs(M2[2,1]) < 1e-20 && abs(M2[2,2]+1) < 1e-20)
                        found[k] = (M2, p2, w2)
                    end
                end
            end
        end
        frontier = nf
    end
    v = collect(values(found))
    sort!(v, by = tr -> Float64(hprox(mob(tr[1], p), p)))     # smallest displacement of p first
    v[1:min(keep, length(v))]
end

# ---------------- the reduction map: z |-> (zred, gamma, gammaperm) with z = gamma*zred --
struct Reduction
    p::CB
    pool::Vector{Tuple{Matrix{CB}, Vector{Int}, String}}
end

wcoord(p::CB, z) = (z - p)/(z - conj(p))
zcoord(p::CB, w) = (conj(p)*w - p)/(w - 1)

function delta_stage(z; maxiter = 200)
    h = ID2; hp = collect(1:9); u = z
    d = hprox(u, W0); it = 0
    while it < maxiter
        it += 1
        bd = d; bm = 0; bu = u
        for (mi, (g, pg, nm)) in enumerate(MOVES)
            uc = mob(minv(g), u)
            dc = hprox(uc, W0)
            if dc < bd - BF(1e-40); bd = dc; bm = mi; bu = uc; end
        end
        bm == 0 && return (u, h, hp, it, true)
        g, pg, nm = MOVES[bm]
        h = h*g; hp = compose9(hp, pg); u = bu; d = bd
    end
    (u, h, hp, maxiter, false)
end

function gamma_reduce(R::Reduction, z; maxpolish = 200)
    u, h, hp, nit, conv = delta_stage(z)
    j  = hp[1]                       # Gamma h = Gamma g_j
    gj = GMAT[j]; gjp = GPER[j]
    zr = mob(gj, u)                  # in g_j * (Delta-reduced region) subset F
    gam  = h*minv(gj)
    gamp = compose9(hp, invperm9(gjp))
    # Gamma-polish: greedily minimise |w(zr)| using short Gamma elements (Dirichlet at p)
    cur = abs(wcoord(R.p, zr)); np = 0
    while np < maxpolish
        np += 1; best = 0; bz = zr; bc = cur
        for (si, (s, sp, sw)) in enumerate(R.pool)
            zc = mob(minv(s), zr)
            cc = abs(wcoord(R.p, zc))
            if cc < bc - BF(1e-40); bc = cc; best = si; bz = zc; end
        end
        best == 0 && break
        s, sp, sw = R.pool[best]
        gam = gam*s; gamp = compose9(gamp, sp); zr = bz; cur = bc
    end
    (zr, gam, gamp, nit, conv, np)
end
