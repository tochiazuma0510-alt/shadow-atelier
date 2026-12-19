# PILOT-2 ben1 -- L4' (FD reduction for Gamma') + gates G-3' a,b,c,d,f,g and [G3'-rho].
#
# spec = scratchpad/pilot2_spec_v1.md v1.1 (sha16 1ff1b9713d2d9207), ruling 1800.
#
# Everything is rebuilt from scratch in pure Julia Complex{BigFloat} (NOT Nemo/Arb) so that
# this file is an INDEPENDENT re-derivation of the L1'/L3' generator matrices; the constants
# are cross-checked against the Arb values exported by pilot2_ben1_L1L3.jl.
#
# Reduction (three stages; the Gamma'-membership decision is EXACT integer permutation
# arithmetic, PILOT-1 ben5 method):
#   (1) Delta-stage : greedy nearest-translate to a Delta-fundamental region (basepoint w0)
#   (2) coset stage : j := 1^{pi(h)};  g_j := delta_a^{k_j};  z_red := g_j u; gamma := h g_j^{-1}
#                     -- gamma's permutation fixes coset 1 BY CONSTRUCTION (asserted)
#   (3) Gamma'-polish: greedily minimise |w(p,.)| over a pool of Gamma' words (Dirichlet at p)
#
# FD(Gamma') = the 9-copy "flower" U_k delta_a^k K around p = z_a, a regular hyperbolic
# 18-gon of circumradius d = acosh(cos(pi/9)/(1-cos(pi/9))); rho = tanh(d/2) = sqrt(2cos(pi/9)-1).

using Printf, LinearAlgebra, JSON3, Random

setprecision(BigFloat, 256)          # 256 bits ~ 77 decimal digits (spec floor: 150 bits)
const BF = BigFloat
const CB = Complex{BigFloat}

kmat(th::BF)   = (c = cos(th/2); s = sin(th/2); CB[c s; -s c])
scalemat(y::BF) = (sy = sqrt(y); CB[sy 0; 0 1/sy])
affmat(x::BF, y::BF) = (sy = sqrt(y); CB[sy x/sy; 0 1/sy])
minv(M) = (d = M[1,1]*M[2,2]-M[1,2]*M[2,1]; CB[M[2,2]/d -M[1,2]/d; -M[2,1]/d M[1,1]/d])
mob(M,z) = (M[1,1]*z + M[1,2])/(M[2,1]*z + M[2,2])
jfac(M,z) = M[2,1]*z + M[2,2]
mpow(M,n) = (R = CB[1 0; 0 1]; for _ in 1:n; R = R*M; end; R)

const PI_BF = BF(pi)
const NORD = 9
const ANG = PI_BF/NORD

# --- kite formula (engine), rebuilt in BigFloat --------------------------------------------
let A = ANG, B = ANG, C = ANG
    global l_k, t_k, x_k, y_k
    l_k = (cos(A)*cos(B) + cos(C))/(sin(A)*sin(B))
    t_k = l_k + sqrt(l_k^2 - 1)
    cotA = cos(A)/sin(A); cotB = cos(B)/sin(B); cscA = 1/sin(A)
    x_k = (t_k^2 - 1)/(2*(cotA + t_k*cotB))
    y_k = sqrt(cscA^2 - (x_k - cotA)^2)
end
const P     = CB(0,1)                       # expansion point p = z_a
const Z_B   = CB(0,1)*t_k
const Z_C   = CB(x_k, y_k)
const Z_CS  = CB(-x_k, y_k)
const KITE  = [P, Z_C, Z_B, Z_CS]
const W0    = sum(KITE)/4                   # interior basepoint of the kite

# frozen orientation variant from pilot2_ben1_L1L3.jl: (mirror,ea,eb,ec) = (false,1,1,1)
const delta_a = kmat(2*ANG)
const delta_b = scalemat(t_k) * kmat(2*ANG) * minv(scalemat(t_k))
const delta_c = affmat(x_k,y_k) * kmat(2*ANG) * minv(affmat(x_k,y_k))
const ID2 = CB[1 0; 0 1]

# --- cross-check against the Arb (Nemo) run ------------------------------------------------
const AR = JSON3.read(read(joinpath(@__DIR__,"pilot2_ben1_L1L3_out.json"), String))
arb(s) = parse(BF, split(strip(String(s), ['[',']']), " +/-")[1])
const RHO = arb(AR.rho_vertices)
println("=== PILOT-2 ben1 / L4' (pure BigFloat, ", precision(BF), " bits) ===")
@printf("XCHK l   : bigfloat=%.40f arb=%.40f  agree(1e-60)=%s\n",
        l_k, arb(AR.l_cosh_d), abs(l_k-arb(AR.l_cosh_d)) < BF(10)^-60)
@printf("XCHK t   : bigfloat=%.40f arb=%.40f  agree(1e-60)=%s\n",
        t_k, arb(AR.t), abs(t_k-arb(AR.t)) < BF(10)^-60)
@printf("XCHK x   : bigfloat=%.40f arb=%.40f  agree(1e-60)=%s\n",
        x_k, arb(AR.x), abs(x_k-arb(AR.x)) < BF(10)^-60)
@printf("XCHK y   : bigfloat=%.40f arb=%.40f  agree(1e-60)=%s\n",
        y_k, arb(AR.y), abs(y_k-arb(AR.y)) < BF(10)^-60)
let PR = delta_c*delta_b*delta_a
    println("XCHK relator delta_c*delta_b*delta_a ~ +-I : ",
        min(maximum(abs.(PR - ID2)), maximum(abs.(PR + ID2))) < BF(10)^-60,
        "   (max|PR-I|=", Float64(maximum(abs.(PR-ID2))),
        " max|PR+I|=", Float64(maximum(abs.(PR+ID2))), ")")
end
println("RHO(from L1L3 vertices) = ", RHO)

# --- permutations (GAP/python cross-checked, member #2) -------------------------------------
const sigma_a = Int.(AR.sigma_a); const sigma_b = Int.(AR.sigma_b); const sigma_c = Int.(AR.sigma_c)
const KEXP    = Int.(AR.transversal_exponents)
invp(p) = (q = similar(p); for i in 1:9; q[p[i]] = i; end; q)
cmp9(p,q) = [q[p[i]] for i in 1:9]           # left_to_right: i^(pq) = (i^p)^q
const MOVES = [(delta_a, sigma_a, "a"), (minv(delta_a), invp(sigma_a), "A"),
               (delta_b, sigma_b, "b"), (minv(delta_b), invp(sigma_b), "B"),
               (delta_c, sigma_c, "c"), (minv(delta_c), invp(sigma_c), "C")]
const GMAT = [mpow(delta_a, KEXP[j]) for j in 1:9]
const GPER = [(q = collect(1:9); for _ in 1:KEXP[j]; q = cmp9(q, sigma_a); end; q) for j in 1:9]
println("TRANSVERSAL_PERM_OK = ", all(GPER[j][1] == j for j in 1:9))

hprox(z1,z2) = abs2(z1-z2)/(2*imag(z1)*imag(z2))       # = cosh d - 1, monotone in d
wco(z) = (z - P)/(z - conj(P))
zco(w) = (conj(P)*w - P)/(w - 1)

# --- exact point-in-kite test (4 geodesic sides) --------------------------------------------
# side of the geodesic through z1,z2 : vertical line -> sign(Re z - a); semicircle -> sign(|z-c|-r)
function side_fun(z1,z2)
    if abs(real(z1) - real(z2)) < BF(10)^-40
        a = real(z1); return z -> real(z) - a
    else
        c = (abs2(z2) - abs2(z1))/(2*(real(z2)-real(z1)))
        r = abs(z1 - c)
        return z -> abs(z - c) - r
    end
end
const KSIDES = [side_fun(KITE[i], KITE[mod1(i+1,4)]) for i in 1:4]
const KSIGN  = [sign(f(W0)) for f in KSIDES]
in_kite(z; tol = BF(10)^-30) = all(KSIGN[i]*KSIDES[i](z) > -tol for i in 1:4)

# --- Gamma' element pool (exact membership: permutation word fixes coset 1) -----------------
function sig_key(M)
    v = [M[1,1],M[1,2],M[2,1],M[2,2]]
    k = findfirst(z -> abs(z) > 1e-12, v)
    s = sign(real(v[k]) == 0 ? imag(v[k]) : real(v[k]))
    (Tuple(round.(Float64.(real.(v)).*s, digits=9)), Tuple(round.(Float64.(imag.(v)).*s, digits=9)))
end
function gamma_pool(maxlen::Int, keep::Int)
    found = Dict{Any,Tuple{Matrix{CB},Vector{Int},String}}()
    frontier = [(ID2, collect(1:9), "")]
    for _ in 1:maxlen
        nf = Vector{Tuple{Matrix{CB},Vector{Int},String}}()
        for (M,pr,wd) in frontier, (g,pg,nm) in MOVES
            M2 = M*g; p2 = cmp9(pr,pg); w2 = wd*nm
            push!(nf,(M2,p2,w2))
            if p2[1] == 1 && maximum(abs.(M2 - ID2)) > 1e-18 && maximum(abs.(M2 + ID2)) > 1e-18
                k = sig_key(M2); haskey(found,k) || (found[k] = (M2,p2,w2))
            end
        end
        frontier = nf
    end
    v = collect(values(found))
    sort!(v, by = tr -> Float64(hprox(mob(tr[1],P),P)))
    v[1:min(keep,length(v))]
end
t0 = time(); const POOL = gamma_pool(5, 240); tpool = time()-t0
println("GAMMA_POOL_SIZE = ", length(POOL), "  (words of length <= 5, built in ",
        round(tpool,digits=1), " s)")
println("GAMMA_POOL_ALL_FIX_COSET1 = ", all(g[2][1] == 1 for g in POOL))

# --- the reduction ---------------------------------------------------------------------------
function delta_stage(z; maxiter=400)
    h = ID2; hp = collect(1:9); u = z; d = hprox(u,W0); it = 0
    while it < maxiter
        it += 1; bd = d; bm = 0; bu = u
        for (mi,(g,pg,nm)) in enumerate(MOVES)
            uc = mob(minv(g), u); dc = hprox(uc, W0)
            if dc < bd - BF(1e-50); bd = dc; bm = mi; bu = uc; end
        end
        bm == 0 && return (u,h,hp,it,true)
        g,pg,nm = MOVES[bm]; h = h*g; hp = cmp9(hp,pg); u = bu; d = bd
    end
    (u,h,hp,maxiter,false)
end

function gamma_reduce(z; maxpolish=400)
    u,h,hp,nit,conv = delta_stage(z)
    inK = in_kite(u)
    j  = hp[1]
    zr = mob(GMAT[j], u)
    gam  = h*minv(GMAT[j])
    gamp = cmp9(hp, invp(GPER[j]))
    cur = abs(wco(zr)); np = 0
    while np < maxpolish
        np += 1; best = 0; bz = zr; bc = cur
        for (si,(s,sp,sw)) in enumerate(POOL)
            zc = mob(minv(s), zr); cc = abs(wco(zc))
            if cc < bc - BF(1e-50); bc = cc; best = si; bz = zc; end
        end
        best == 0 && break
        s,sp,sw = POOL[best]; gam = gam*s; gamp = cmp9(gamp,sp); zr = bz; cur = bc
    end
    (zr, gam, gamp, nit, conv, np, inK)
end

# --- sample points ----------------------------------------------------------------------------
Random.seed!(20260829)
pts = CB[]
for m in 0:199                                   # 200 points from the w-disk
    r  = BF(0.05) + BF(0.93)*BF(m)/BF(199)
    th = 2*PI_BF*BF(rand())
    push!(pts, zco(r*exp(CB(0,1)*th)))
end
for _ in 1:200                                   # 200 random points in H
    u = BF(-25) + BF(50)*BF(rand()); v = BF(0.05) + BF(45)*BF(rand())
    push!(pts, CB(u,v))
end
println("N_SAMPLE_POINTS = ", length(pts))

t0 = time()
res = [gamma_reduce(z) for z in pts]
tred = time()-t0
@printf("REDUCTION_TIME = %.2f s  (%.1f ms / point)\n", tred, 1000*tred/length(pts))

conv_all   = all(r[5] for r in res)
memb_all   = all(r[3][1] == 1 for r in res)
absw       = [abs(wco(r[1])) for r in res]
maxabsw    = maximum(absw)
inkite_frac= count(r -> r[7], res)/length(res)
# gamma * z_red = z  (numeric identity of the exact permutation-certified Gamma' element)
orbit_err  = maximum(abs(mob(r[2], r[1]) - z) for (r,z) in zip(res,pts))
println("\n=== G-3' gates ===")
println("[G3'-f] termination (all Delta-stages converged) : ", conv_all)
println("[G3'-b] EXACT Gamma'-membership (permutation word fixes coset 1), failures = ",
        count(r -> r[3][1] != 1, res), " / ", length(res), "  PASS = ", memb_all)
@printf("        numeric check  max |gamma*z_red - z| = %.3e\n", Float64(orbit_err))
@printf("        Delta-stage landed inside the kite : %.1f %% of points\n", 100*inkite_frac)

# [G3'-a] idempotency
idem = true; idemerr = BF(0)
for r in res[1:80]
    global idem, idemerr
    r2 = gamma_reduce(r[1])
    e = abs(r2[1] - r[1]); idemerr = max(idemerr,e); e < BF(10)^-30 || (idem = false)
end
@printf("[G3'-a] idempotency red(red(z)) = red(z) on 80 points : %s (max err %.3e)\n",
        idem, Float64(idemerr))

# [G3'-c] Gamma'-equivariance
equi = true; equierr = BF(0)
for (i,r) in enumerate(res[1:60])
    global equi, equierr
    s = POOL[1 + (i % 12)][1]
    r2 = gamma_reduce(mob(s, pts[i]))
    e = abs(r2[1] - r[1]); equierr = max(equierr,e); e < BF(10)^-25 || (equi = false)
end
@printf("[G3'-c] Gamma'-equivariance red(g'z)=red(z), 60 points x 12 pool elements : %s (max err %.3e)\n",
        equi, Float64(equierr))

# [G3'-g] VW (12) automorphy identity  |j(gamma^-1,z)|^2 Im(z_red) = Im(z)
autoerr = BF(0)
for (r,z) in zip(res,pts)
    global autoerr
    g = minv(r[2])
    autoerr = max(autoerr, abs(abs2(jfac(g,z))*imag(r[1]) - imag(z))/max(imag(z),BF(1)))
end
@printf("[G3'-g] |j(gamma^-1,z)|^2 Im(z_red) = Im(z) : max rel err %.3e  PASS = %s\n",
        Float64(autoerr), autoerr < BF(10)^-30)

# [G3'-d] edge pairing closure: 18 boundary edges of the flower, each paired by a Gamma' element
edgepts = CB[]
for k in 0:8, (v1,v2) in ((Z_C,Z_B), (Z_B,Z_CS))
    global edgepts
    gk = mpow(delta_a,k)
    a1 = wco(mob(gk,v1)); a2 = wco(mob(gk,v2))
    for s in (BF(0.35), BF(0.5), BF(0.65))       # 3 interior points per edge (disk chord param)
        push!(edgepts, zco(a1 + s*(a2-a1)))      # chord point: strictly inside the flower
    end
end
# push each edge point just OUTSIDE the flower along the geodesic through p (radial in w)
edgeouts = [zco(wco(z)*(1+BF("1e-4"))) for z in edgepts]
eres = [gamma_reduce(z) for z in edgeouts]
epairs = unique([sig_key(r[2]) for r in eres if maximum(abs.(r[2]-ID2)) > 1e-18])
println("[G3'-d] edge test: ", length(edgeouts), " points just outside the 18 flower edges")
println("        all reduced by a NONTRIVIAL Gamma' element : ",
        all(maximum(abs.(r[2]-ID2)) > 1e-18 for r in eres))
println("        all such elements exact-Gamma' (perm fixes 1) : ", all(r[3][1]==1 for r in eres))
println("        number of distinct pairing elements found : ", length(epairs))
println("        max |w| of the reduced edge points : ", Float64(maximum(abs(wco(r[1])) for r in eres)))

# --- [G3'-rho] -------------------------------------------------------------------------------
println("\n=== [G3'-rho] rho measurement ===")
@printf("rho_FD_vertices (exact, L1L3)      = %.30f\n", RHO)
@printf("rho_measured_random (400 points)   = %.30f\n", maxabsw)
@printf("  <= rho_FD ?                      = %s\n", maxabsw <= RHO + BF(10)^-30)
@printf("  quantiles |w(z_red)| : min %.6f  median %.6f  p90 %.6f  max %.6f\n",
        Float64(minimum(absw)), Float64(sort(absw)[length(absw)÷2]),
        Float64(sort(absw)[Int(floor(0.9*length(absw)))]), Float64(maxabsw))

# "rows actually used": VW-style sample circles (this is what build_A will feed the matrix)
rowmax = BF(0); rowdat = Dict{String,Float64}()
for rr in (BF("0.90"), BF("0.92"), RHO*BF("0.995"))
    global rowmax
    mx = BF(0)
    for m in 0:119
        th = 2*PI_BF*(BF(m) + BF("0.1379"))/120
        w = rr*exp(CB(0,1)*th)
        r = gamma_reduce(zco(w))
        mx = max(mx, abs(wco(r[1])))
    end
    rowmax = max(rowmax, mx)
    rowdat[@sprintf("%.6f", Float64(rr))] = Float64(mx)
    @printf("  sample circle |w|=%.6f  ->  max |w(z_red)| over 120 rows = %.12f\n",
            Float64(rr), Float64(mx))
end
rho_used = max(rowmax, maxabsw)
@printf("rho_measured_all (random + rows)   = %.30f\n", rho_used)
@printf("rho_REPORTED (max over FD vertices, = sup over the FD) = %.30f\n", RHO)

println("\n--- N(D) from rho_REPORTED ---")
NofD(D,rho) = Int(ceil(Float64(D*log(BF(10))/(-log(rho)))))
for D in (15,20,25,30)
    @printf("N(D=%2d) = %d\n", D, NofD(D,RHO))
end
println("A1_BAND_N20 = ", NofD(20,RHO), "  ( <1000 => direct method / [1000,1400] => coordinator ruling / >1400 => A-1 required )")

open(joinpath(@__DIR__,"pilot2_ben1_L4_out.json"),"w") do io
    JSON3.pretty(io, Dict(
        "schema" => "pilot2-ben1-L4/v1",
        "prec_bits" => precision(BF),
        "n_sample_points" => length(pts),
        "pool_size" => length(POOL),
        "reduction_ms_per_point" => 1000*tred/length(pts),
        "G3a_idempotent" => idem, "G3b_exact_membership" => memb_all,
        "G3c_equivariant" => equi, "G3f_termination" => conv_all,
        "G3g_automorphy" => autoerr < BF(10)^-30,
        "G3d_edge_pairs_found" => length(epairs),
        "G3d_all_nontrivial" => all(maximum(abs.(r[2]-ID2)) > 1e-18 for r in eres),
        "delta_stage_in_kite_fraction" => inkite_frac,
        "orbit_err" => Float64(orbit_err),
        "rho_fd_vertices" => string(RHO),
        "rho_measured_random" => string(maxabsw),
        "rho_measured_rows" => rowdat,
        "N15" => NofD(15,RHO), "N20" => NofD(20,RHO),
        "N25" => NofD(25,RHO), "N30" => NofD(30,RHO)))
end
println("\nEXPORTED= scratchpad/pilot2_ben1_L4_out.json")
println("DONE")
