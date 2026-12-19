# PILOT-2 ben1 -- L4' boundary scan: measures the fundamental domain that the reduction
# ACTUALLY produces (not the one we predicted), by bisecting the radius in the w-disk along
# many directions.  Gives (i) an independent measurement of rho, (ii) the inradius,
# (iii) the 18-fold symmetry, (iv) a sharp [G3'-d] edge-pairing test.
#
# spec = scratchpad/pilot2_spec_v1.md v1.1, ruling 1800.  Setup identical to
# pilot2_ben1_L4_reduce.jl (duplicated so this file runs standalone in a few minutes).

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

println("=== PILOT-2 ben1 / L4' FD boundary scan ===")
println("RHO (predicted, = FD circumradius in w) = ", RHO)

# a point is "fixed" by the reduction iff red(z) = z
isfixed(w) = (r = gamma_reduce(zco(w)); abs(r[1] - zco(w)) < BF(10)^-40)

const NDIR = 180
t0 = time()
rstar = BF[]
for i in 0:NDIR-1
    th = 2*PI_BF*BF(i)/NDIR
    lo = BF("0.30"); hi = BF("0.999")
    @assert isfixed(lo*exp(CB(0,1)*th))
    for _ in 1:44
        mid = (lo+hi)/2
        if isfixed(mid*exp(CB(0,1)*th)); lo = mid; else; hi = mid; end
    end
    push!(rstar, lo)
end
@printf("boundary scan: %d directions, %.1f s\n", NDIR, time()-t0)
rmax = maximum(rstar); rmin = minimum(rstar)
@printf("r*(theta) max = %.30f   (predicted rho = %.30f)\n", rmax, RHO)
@printf("r*(theta) min = %.30f   (= inradius of the FD in the w-disk)\n", rmin)
@printf("MEASURED_RHO_EQUALS_PREDICTED (1e-12) = %s\n", abs(rmax - RHO) < BF(10)^-12)
@printf("MEASURED_RHO_LE_PREDICTED = %s\n", rmax <= RHO + BF(10)^-30)
# 18-fold dihedral symmetry: r*(theta) should have period 2pi/18 on this grid (180/18 = 10)
sym = maximum(abs(rstar[i] - rstar[mod1(i+10, NDIR)]) for i in 1:NDIR)
@printf("PERIOD_2pi/18_SYMMETRY: max |r*(t) - r*(t+2pi/18)| = %.3e\n", Float64(sym))
sym9 = maximum(abs(rstar[i] - rstar[mod1(i+20, NDIR)]) for i in 1:NDIR)
@printf("PERIOD_2pi/9_SYMMETRY : max |r*(t) - r*(t+2pi/9)|  = %.3e\n", Float64(sym9))

# --- [G3'-d] edge-pairing closure ------------------------------------------------------------
# (i) every point just OUTSIDE the boundary is carried back into the FD by an exact Gamma'
#     element (the reduction's own certificate), landing on the boundary.
allexact = true; allnontriv = true; maxw_after = BF(0); usedkeys = Dict{Any,Int}()
for i in 0:NDIR-1
    global allexact, allnontriv, maxw_after
    th = 2*PI_BF*BF(i)/NDIR
    w  = (rstar[i+1] + BF(10)^-9)*exp(CB(0,1)*th)
    r  = gamma_reduce(zco(w))
    nontriv = maximum(abs.(r[2]-ID2)) > 1e-18 && maximum(abs.(r[2]+ID2)) > 1e-18
    allnontriv &= nontriv
    allexact  &= (r[3][1] == 1)
    maxw_after = max(maxw_after, abs(wco(r[1])))
    if nontriv; k = sig_key(r[2]); usedkeys[k] = get(usedkeys,k,0)+1; end
end
println("\n[G3'-d](i) just-outside test at ", NDIR, " directions:")
println("        every point moved by a NONTRIVIAL element : ", allnontriv)
println("        every such element is exact-Gamma' (perm fixes coset 1) : ", allexact)
@printf("        max |w| after pairing = %.12f  (<= rho ? %s)\n",
        Float64(maxw_after), maxw_after <= RHO + BF(10)^-20)
println("        (distinct WORDS the greedy happened to apply = ", length(usedkeys),
        " -- this is NOT the side-pairing count: the greedy may compose several pool elements)")

# (ii) the actual SIDE-PAIRING set.  The measured FD is a REGULAR 18-gon (exact 2pi/18
#      dihedral symmetry above), so all 18 sides are congruent and every side-pairing
#      element gamma satisfies d(p, gamma p) = 2*d_r  (d_r = inradius) -- the MINIMAL
#      displacement in Gamma'.  So: enumerate Gamma' by displacement and count the minimisers.
POOLB = gamma_pool(6, 2000)                       # words of length <= 6, sorted by displacement
disp  = [hprox(mob(s,P),P) for (s,sp,sw) in POOLB]     # = cosh d(p,gamma p) - 1
dmin  = minimum(disp)
mins  = [i for i in eachindex(disp) if abs(disp[i]-dmin) < BF(10)^-30]
d_r   = 2*atanh(rmin)                                   # inradius in H from the measured w-inradius
println("[G3'-d](ii) side-pairing set (minimal-displacement elements of Gamma'):")
println("        identification pool = ", length(POOLB), " elements (words of length <= 6)")
@printf("        min displacement  cosh d(p,gamma p) - 1 = %.20f
", dmin)
@printf("        predicted 2*inradius: cosh(2 d_r) - 1   = %.20f   (d_r = %.20f)
",
        cosh(2*d_r)-1, d_r)
@printf("        AGREE (1e-9, limited by the bisection accuracy of r_min) = %s
",
        abs(dmin - (cosh(2*d_r)-1)) < BF(10)^-9)
println("        number of minimisers = ", length(mins), "   (predicted 18)")
sidemats = [(POOLB[i][1], POOLB[i][2]) for i in mins]
closed_inv = all(any(sig_key(minv(s))==sig_key(t) for (t,_) in sidemats) for (s,_) in sidemats)
println("        closed under inverse = ", closed_inv)
println("        all exact-Gamma' (perm fixes coset 1) = ", all(sp[1]==1 for (_,sp) in sidemats))
@printf("        next displacement above the minimum = %.20f  (gap ratio %.4f)
",
        minimum([disp[i] for i in eachindex(disp) if disp[i] > dmin + BF(10)^-30]),
        Float64(minimum([disp[i] for i in eachindex(disp) if disp[i] > dmin + BF(10)^-30])/dmin))
println("        |trace| values = ",
        sort(unique([round(Float64(abs(real(s[1,1]+s[2,2]))), digits=8) for (s,_) in sidemats])))
# (iii) which of the minimal-displacement elements actually SUPPORT a side (bisector meets
#       the boundary)?  m lies on side S_gamma  <=>  |w(gamma^-1 m)| = |w(m)|.
supp = Dict{Any,Int}(); suppmats = Any[]; percnt = Int[]
for i in 0:NDIR-1
    global supp, suppmats
    th = 2*PI_BF*BF(i)/NDIR
    m  = zco(rstar[i+1]*exp(CB(0,1)*th)); wm = abs(wco(m)); c = 0
    for (s,sp) in sidemats
        if abs(abs(wco(mob(minv(s),m))) - wm) < BF(10)^-10
            k = sig_key(s); haskey(supp,k) || push!(suppmats,(s,sp))
            supp[k] = get(supp,k,0)+1; c += 1
        end
    end
    push!(percnt, c)
end
println("[G3'-d](iii) minimal-displacement elements whose bisector actually meets the boundary:")
println("        supporting elements = ", length(suppmats), "   (predicted 18 = number of sides)")
println("        non-supporting (vertex-only neighbours) = ", length(sidemats)-length(suppmats))
println("        sides through a boundary point: min/max over ", NDIR, " directions = ",
        minimum(percnt), " / ", maximum(percnt), "  (1 generic, 2 at a vertex)")
println("        closed under inverse = ",
        all(any(sig_key(minv(s))==sig_key(t) for (t,_) in suppmats) for (s,_) in suppmats))
pairs = suppmats

open(joinpath(@__DIR__,"pilot2_ben1_L4_boundary_out.json"),"w") do io
    JSON3.pretty(io, Dict(
        "schema" => "pilot2-ben1-L4-boundary/v1",
        "n_directions" => NDIR,
        "rho_predicted" => string(RHO),
        "rho_measured_boundary" => string(rmax),
        "inradius_measured" => string(rmin),
        "rho_measured_eq_predicted_1e12" => abs(rmax-RHO) < BF(10)^-12,
        "sym_period_2pi_over_18" => Float64(sym),
        "sym_period_2pi_over_9" => Float64(sym9),
        "min_displacement_elements" => length(sidemats),
        "side_pairings_found" => length(pairs),
        "side_pairings_closed_under_inverse" => closed_inv,
        "greedy_words_used" => length(usedkeys),
        "all_exact_gamma" => allexact, "all_nontrivial" => allnontriv,
        "max_w_after_pairing" => Float64(maxw_after)))
end
println("\nEXPORTED= scratchpad/pilot2_ben1_L4_boundary_out.json")
println("DONE")
