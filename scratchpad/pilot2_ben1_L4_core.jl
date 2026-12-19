# PILOT-2 ben1 -- L4' core: shared setup (Delta(9,9,9) generators in pure BigFloat, the
# 9-copy flower transversal, the Gamma' pool and the exact-membership reduction).
# Extracted verbatim from pilot2_ben1_L4_boundary.jl so that the cost harness reuses the
# SAME reduction that the G-3' gates certified.
using Printf, LinearAlgebra, JSON3

setprecision(BigFloat, 256)
const BF = BigFloat
const CB = Complex{BigFloat}

kmat(th::BF)   = (c = cos(th/2); s = sin(th/2); CB[c s; -s c])
scalemat(y::BF) = (sy = sqrt(y); CB[sy 0; 0 1/sy])
affmat(x::BF, y::BF) = (sy = sqrt(y); CB[sy x/sy; 0 1/sy])
minv(M) = (d = M[1,1]*M[2,2]-M[1,2]*M[2,1]; CB[M[2,2]/d -M[1,2]/d; -M[2,1]/d M[1,1]/d])
mob(M,z) = (M[1,1]*z + M[1,2])/(M[2,1]*z + M[2,2])
mpow(M,n) = (R = CB[1 0; 0 1]; for _ in 1:n; R = R*M; end; R)

const PI_BF = BF(pi); const ANG = PI_BF/9
let A = ANG
    global l_k, t_k, x_k, y_k
    l_k = (cos(A)*cos(A) + cos(A))/(sin(A)*sin(A))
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

const AR = JSON3.read(read(joinpath(@__DIR__,"pilot2_ben1_L1L3_out.json"), String))
arb(s) = parse(BF, split(strip(String(s), ['[',']']), " +/-")[1])
const RHO = arb(AR.rho_vertices)
const sigma_a = Int.(AR.sigma_a); const sigma_b = Int.(AR.sigma_b); const sigma_c = Int.(AR.sigma_c)
const KEXP = Int.(AR.transversal_exponents)
invp(p) = (q = similar(p); for i in 1:9; q[p[i]] = i; end; q)
cmp9(p,q) = [q[p[i]] for i in 1:9]
const MOVES = [(delta_a,sigma_a,"a"),(minv(delta_a),invp(sigma_a),"A"),
               (delta_b,sigma_b,"b"),(minv(delta_b),invp(sigma_b),"B"),
               (delta_c,sigma_c,"c"),(minv(delta_c),invp(sigma_c),"C")]
const GMAT = [mpow(delta_a,KEXP[j]) for j in 1:9]
const GPER = [(q=collect(1:9); for _ in 1:KEXP[j]; q=cmp9(q,sigma_a); end; q) for j in 1:9]
hprox(z1,z2) = abs2(z1-z2)/(2*imag(z1)*imag(z2))
wco(z) = (z-P)/(z-conj(P)); zco(w) = (conj(P)*w-P)/(w-1)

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
    h = ID2; hp = collect(1:9); u = z; d = hprox(u,W0); it = 0
    while it < maxiter
        it += 1; bd = d; bm = 0; bu = u
        for (mi,(g,pg,nm)) in enumerate(MOVES)
            uc = mob(minv(g),u); dc = hprox(uc,W0)
            if dc < bd - BF(1e-50); bd = dc; bm = mi; bu = uc; end
        end
        bm == 0 && return (u,h,hp,it,true)
        g,pg,nm = MOVES[bm]; h = h*g; hp = cmp9(hp,pg); u = bu; d = bd
    end
    (u,h,hp,maxiter,false)
end
function gamma_reduce(z; maxpolish=400)
    u,h,hp,nit,conv = delta_stage(z)
    j = hp[1]; zr = mob(GMAT[j],u); gam = h*minv(GMAT[j]); gamp = cmp9(hp,invp(GPER[j]))
    cur = abs(wco(zr)); np = 0
    while np < maxpolish
        np += 1; best = 0; bz = zr; bc = cur
        for (si,(s,sp,sw)) in enumerate(POOL)
            zc = mob(minv(s),zr); cc = abs(wco(zc))
            if cc < bc - BF(1e-50); bc = cc; best = si; bz = zc; end
        end
        best == 0 && break
        s,sp,sw = POOL[best]; gam = gam*s; gamp = cmp9(gamp,sp); zr = bz; cur = bc
    end
    (zr,gam,gamp,nit,conv,np)
end

