# PILOT-2 ben4 / step B -- hyperbolic core for Delta(5,5,5) and the KMSV Example 5.26 triple.
#
# spec = scratchpad/pilot2_spec_v1.md v1.1, sec.4.3 (L6') ; ruling 1803 (ben4 dispatch) step 0:
# "run KMSV Example 5.26 ((5,5,5), genus 2, hyperelliptic) as a SECOND calibration point,
#  with the same machinery as ben3".
#
# This is ben3's CAL core (scratchpad/pilot2_ben3_c_core.jl), itself ben1's certified L4' core,
# with exactly three changes, all parameters and none logic:
#     ANG   pi/7  ->  pi/5
#     DEG   7     ->  5
#     the permutation triple  ->  KMSV Example 5.26:  sigma_0 = sigma_1 = (1 2 3 4 5),
#                                                      sigma_inf = (1 4 2 5 3)   [Z/5Z]
using Printf, LinearAlgebra, JSON3

setprecision(BigFloat, 256)
const BF = BigFloat
const CB = Complex{BigFloat}

const DEG = 5
const NN  = 5                       # the (n,n,n) of the triangle group

kmat(th::BF)    = (c = cos(th/2); s = sin(th/2); CB[c s; -s c])
scalemat(y::BF) = (sy = sqrt(y); CB[sy 0; 0 1/sy])
affmat(x::BF, y::BF) = (sy = sqrt(y); CB[sy x/sy; 0 1/sy])
minv(M) = (d = M[1,1]*M[2,2]-M[1,2]*M[2,1]; CB[M[2,2]/d -M[1,2]/d; -M[2,1]/d M[1,1]/d])
mob(M,z) = (M[1,1]*z + M[1,2])/(M[2,1]*z + M[2,2])
mpow(M,n) = (R = CB[1 0; 0 1]; for _ in 1:abs(n); R = R*(n>0 ? M : minv(M)); end; R)

const PI_BF = BF(pi); const ANG = PI_BF/NN
let A = ANG
    global l_k, t_k, x_k, y_k
    l_k = (cos(A)*cos(A) + cos(A))/(sin(A)*sin(A))      # cosh of the equilateral side
    t_k = l_k + sqrt(l_k^2 - 1)
    cotA = cos(A)/sin(A); cscA = 1/sin(A)
    x_k = (t_k^2 - 1)/(2*(cotA + t_k*cotA))
    y_k = sqrt(cscA^2 - (x_k - cotA)^2)
end
const P = CB(0,1); const Z_B = CB(0,1)*t_k; const Z_C = CB(x_k,y_k); const Z_CS = CB(-x_k,y_k)
const KITE = [P, Z_C, Z_B, Z_CS]; const W0 = sum(KITE)/4
const delta_a = kmat(2*ANG)
const delta_b = scalemat(t_k) * kmat(2*ANG) * minv(scalemat(t_k))
const delta_c = affmat(x_k,y_k) * kmat(2*ANG) * minv(affmat(x_k,y_k))
const ID2 = CB[1 0; 0 1]

# ---------------------------------------------------------------------------------------
# the KMSV Example 5.26 triple (printed p.49, read from the page image pilot2 ben4 step B)
#   sigma_0 = sigma_1 = (1 2 3 4 5)   sigma_inf = (1 4 2 5 3)      generating Z/5Z
# stored as IMAGE LISTS; composition is LEFT TO RIGHT (i^(ab) = (i^a)^b), spec sec.1.1.
# ---------------------------------------------------------------------------------------
cyc(c, n) = (p = collect(1:n); for i in 1:length(c); p[c[i]] = c[mod1(i+1, length(c))]; end; p)
const sigma_a = cyc([1,2,3,4,5], DEG)
const sigma_b = cyc([1,2,3,4,5], DEG)
const sigma_c = cyc([1,4,2,5,3], DEG)

invp(p) = (q = similar(p); for i in 1:length(p); q[p[i]] = i; end; q)
cmpp(p,q) = [q[p[i]] for i in 1:length(p)]
ppow(p,k) = (q = collect(1:length(p)); pp = k >= 0 ? p : invp(p); for _ in 1:abs(k); q = cmpp(q,pp); end; q)

# flower transversal: g_j = delta_a^{KEXP[j]} with 1^(sigma_a^{KEXP[j]}) = j
const KEXP = let e = zeros(Int, DEG); q = collect(1:DEG)
    for k in 0:DEG-1
        e[q[1]] = k
        q = cmpp(q, sigma_a)
    end
    e
end

const MOVES = [(delta_a,sigma_a,"a"),(minv(delta_a),invp(sigma_a),"A"),
               (delta_b,sigma_b,"b"),(minv(delta_b),invp(sigma_b),"B"),
               (delta_c,sigma_c,"c"),(minv(delta_c),invp(sigma_c),"C")]
const GMAT = [mpow(delta_a,KEXP[j]) for j in 1:DEG]
const GPER = [ppow(sigma_a, KEXP[j]) for j in 1:DEG]
hprox(z1,z2) = abs2(z1-z2)/(2*imag(z1)*imag(z2))
wco(z) = (z-P)/(z-conj(P)); zco(w) = (conj(P)*w-P)/(w-1)

# ---------------------------------------------------------------------------------------
# rho: exact closed form, derived (not transcribed).
#   the (n,n,n) triangle is EQUILATERAL with all angles A = pi/n; the hyperbolic law of
#   cosines for angles gives cosh(s) = cos A / (1 - cos A) for the side s, so every one
#   of the 2n vertices of the flower sits at distance s from the centre p, and
#       rho^2 = tanh^2(s/2) = (cosh s - 1)/(cosh s + 1) = 2 cos(pi/n) - 1.
#   ben1 certified the n = 9 instance of exactly this formula.
# ---------------------------------------------------------------------------------------
const RHO_CLOSED = sqrt(2*cos(PI_BF/NN) - 1)
const RHO = RHO_CLOSED

# FD vertices: the flower is the union of the DEG rotated kites
fd_vertices() = [mob(mpow(delta_a,k), v) for k in 0:DEG-1 for v in (Z_C, Z_B)]

function sig_key(M)
    v = [M[1,1],M[1,2],M[2,1],M[2,2]]
    k = findfirst(z -> abs(z) > 1e-12, v)
    s = sign(real(v[k]) == 0 ? imag(v[k]) : real(v[k]))
    (Tuple(round.(Float64.(real.(v)).*s, digits=9)), Tuple(round.(Float64.(imag.(v)).*s, digits=9)))
end
function gamma_pool(maxlen::Int, keep::Int)
    found = Dict{Any,Tuple{Matrix{CB},Vector{Int},String}}()
    frontier = [(ID2, collect(1:DEG), "")]
    for _ in 1:maxlen
        nf = Vector{Tuple{Matrix{CB},Vector{Int},String}}()
        for (M,pr,wd) in frontier, (g,pg,nm) in MOVES
            M2 = M*g; p2 = cmpp(pr,pg); w2 = wd*nm
            push!(nf,(M2,p2,w2))
            if p2[1] == 1 && maximum(abs.(M2-ID2)) > 1e-18 && maximum(abs.(M2+ID2)) > 1e-18
                k = sig_key(M2); haskey(found,k) || (found[k] = (M2,p2,w2))
            end
        end
        frontier = nf
    end
    v = collect(values(found)); sort!(v, by = tr -> Float64(hprox(mob(tr[1],P),P)))
    v[1:min(keep,length(v))]
end
const POOL = gamma_pool(5, 240)

function delta_stage(z; maxiter=400)
    h = ID2; hp = collect(1:DEG); u = z; d = hprox(u,W0); it = 0
    while it < maxiter
        it += 1; bd = d; bm = 0; bu = u
        for (mi,(g,pg,nm)) in enumerate(MOVES)
            uc = mob(minv(g),u); dc = hprox(uc,W0)
            if dc < bd - BF(1e-50); bd = dc; bm = mi; bu = uc; end
        end
        bm == 0 && return (u,h,hp,it,true)
        g,pg,nm = MOVES[bm]; h = h*g; hp = cmpp(hp,pg); u = bu; d = bd
    end
    (u,h,hp,maxiter,false)
end
function gamma_reduce(z; maxpolish=400)
    u,h,hp,nit,conv = delta_stage(z)
    j = hp[1]; zr = mob(GMAT[j],u); gam = h*minv(GMAT[j]); gamp = cmpp(hp,invp(GPER[j]))
    cur = abs(wco(zr)); np = 0
    while np < maxpolish
        np += 1; best = 0; bz = zr; bc = cur
        for (si,(s,sp,sw)) in enumerate(POOL)
            zc = mob(minv(s),zr); cc = abs(wco(zc))
            if cc < bc - BF(1e-50); bc = cc; best = si; bz = zc; end
        end
        best == 0 && break
        s,sp,sw = POOL[best]; gam = gam*s; gamp = cmpp(gamp,sp); zr = bz; cur = bc
    end
    (zr,gam,gamp,nit,conv,np)
end

nothing
