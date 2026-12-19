# PILOT-2 ben3 / CAL -- the L1'-L4' gates for (7,7,7), re-run of ben1's G-1'/G-2'/G-3'.
include(joinpath(@__DIR__, "pilot2_ben3_c_core.jl"))
using Random, JSON3, Printf

O = Dict{String,Any}()
put(k,v) = (O[k] = v; println(rpad(k,52), " ", v))

println("="^78); println("G1  group layer (7,7,7) / KMSV Example 5.27"); println("="^78)
ctype(p) = (n=length(p); seen=falses(n); cs=Int[]; for i in 1:n; if !seen[i]; l=0; j=i;
    while !seen[j]; seen[j]=true; j=p[j]; l+=1; end; push!(cs,l); end; end; sort(cs, rev=true))
put("cycle types (sigma_a,sigma_b,sigma_c)", (ctype(sigma_a), ctype(sigma_b), ctype(sigma_c)))
rel_cba = cmpp(cmpp(sigma_c, sigma_b), sigma_a)          # left-to-right:  sigma_c sigma_b sigma_a
rel_abc = cmpp(cmpp(sigma_a, sigma_b), sigma_c)
put("G1b relator sigma_inf*sigma_1*sigma_0 = id", rel_cba == collect(1:DEG))
put("G1b other order sigma_0*sigma_1*sigma_inf = id", rel_abc == collect(1:DEG))
# group generated
function genclose(gens, n)
    S = Set{Vector{Int}}(); id = collect(1:n); push!(S, id); frontier = [id]
    while !isempty(frontier)
        nf = Vector{Vector{Int}}()
        for p in frontier, g in gens
            q = cmpp(p,g); if !(q in S); push!(S,q); push!(nf,q); end
        end
        frontier = nf
    end
    S
end
G = genclose([sigma_a, sigma_b], DEG)
put("G1c |<sigma_0,sigma_1>|", length(G))
put("G1c is PSL(2,7) order 168", length(G) == 168)
tr_ = length(Set([p[1] for p in G]))
put("G1c transitive", tr_ == DEG)
# centralizer of G in S_7  (=> Aut of the dessin).  Full S_7 scan, 5040 permutations.
function allperms(n)
    out = Vector{Vector{Int}}(); cur = Int[]
    function rec(rem)
        isempty(rem) && (push!(out, copy(cur)); return)
        for x in rem
            push!(cur, x); rec(filter(!=(x), rem)); pop!(cur)
        end
    end
    rec(collect(1:n)); out
end
function centralizer_order(G, n)
    c = 0
    for p in allperms(n)
        ok = true
        for g in G
            if cmpp(cmpp(invp(p), g), p) != g; ok = false; break; end
        end
        ok && (c += 1)
    end
    c
end
put("G1g |C_{S_7}(G)| = |Aut(dessin)|", centralizer_order(G, DEG))
put("G1e 2g-2 = -2d + 3(d-1)", -2*DEG + 3*(DEG-1))
put("G1e genus", div(-2*DEG + 3*(DEG-1), 2) + 1)
put("transversal exponents KEXP", KEXP)
put("transversal check 1^(sigma_a^KEXP[j]) == j", all(ppow(sigma_a,KEXP[j])[1] == j for j in 1:DEG))

println(); println("="^78); println("G2  triangle group Delta(7,7,7)"); println("="^78)
ispmI(M) = maximum(abs.(M-ID2)) < 1e-40 || maximum(abs.(M+ID2)) < 1e-40
put("G2a delta_a^7 = +-I", ispmI(mpow(delta_a,7)))
put("G2a delta_b^7 = +-I", ispmI(mpow(delta_b,7)))
put("G2a delta_c^7 = +-I", ispmI(mpow(delta_c,7)))
put("G2a delta_a^1..6 != +-I", all(!ispmI(mpow(delta_a,k)) for k in 1:6))
put("G2b delta_c*delta_b*delta_a = +-I", ispmI(delta_c*delta_b*delta_a))
put("G2c |tr(delta_a)| vs 2cos(pi/7)", Float64(abs(abs(tr(delta_a)) - 2*cos(PI_BF/7))))
put("G2c equilateral: d(za,zb) == d(za,zc)",
    Float64(abs(hprox(P,Z_B) - hprox(P,Z_C))))
put("G2c cosh(d(za,zb)) == l_k = cos A/(1-cos A)",
    Float64(abs((1+hprox(P,Z_B)) - cos(ANG)/(1-cos(ANG)))))
# areas
tri_area = PI_BF - 3*ANG
put("G2d triangle area = pi - 3pi/7", Float64(tri_area))
put("G2d kite area (2 triangles) = 2pi(1-3/7)", Float64(2*tri_area))
put("G2d FD area = 7*kite", Float64(DEG*2*tri_area))
put("G2d Gauss-Bonnet 2pi(2g-2) = 8pi", Float64(2*PI_BF*4))
put("G2d areas agree", Float64(abs(DEG*2*tri_area - 2*PI_BF*4)) < 1e-60)

println(); println("="^78); println("RHO  three independent routes"); println("="^78)
put("rho closed form sqrt(2cos(pi/7)-1)", string(RHO_CLOSED))
vs = fd_vertices()
rv = maximum(abs.(wco.(vs)))
put("rho from the 14 flower vertices", string(rv))
put("  agreement with closed form", Float64(abs(rv - RHO_CLOSED)))
put("  all 14 vertices equidistant (max spread)", Float64(maximum(abs.(wco.(vs))) - minimum(abs.(wco.(vs)))))
# boundary scan: for 180 directions, bisect on |w| to find the FD boundary
function boundary_radius(theta::BF; lo=BF(0.01), hi=BF(0.999), iters=120)
    inside(r) = begin
        z = zco(r*exp(CB(0,1)*theta))
        zr,gam,gamp,nit,conv,np = gamma_reduce(z)
        abs(wco(zr) - r*exp(CB(0,1)*theta)) < 1e-25
    end
    a, b = lo, hi
    for _ in 1:iters
        m = (a+b)/2
        inside(m) ? (a = m) : (b = m)
    end
    a
end
NBD = 60
bmax = BF(0)
for i in 0:NBD-1
    th = 2*PI_BF*BF(i)/NBD
    global bmax = max(bmax, boundary_radius(th))
end
put("rho from boundary bisection ($NBD directions)", string(bmax))
put("  agreement with closed form", Float64(abs(bmax - RHO_CLOSED)))
# random reduced points
Random.seed!(20260829)
mx = BF(0)
for _ in 1:400
    r = BF(rand())*BF("0.98"); th = 2*PI_BF*BF(rand())
    z = zco(r*exp(CB(0,1)*th))
    zr,gam,gamp,nit,conv,np = gamma_reduce(z)
    global mx = max(mx, abs(wco(zr)))
end
put("rho from 400 random reduced points (lower bd)", string(mx))
put("  <= closed form", mx <= RHO_CLOSED)

println(); println("="^78); println("G3  reduction gates"); println("="^78)
Random.seed!(4242)
nbad = 0; nmem = 0; nidem = 0; ntest = 200; maxerr = BF(0)
for _ in 1:ntest
    r = BF(0.3) + BF(rand())*BF("0.68"); th = 2*PI_BF*BF(rand())
    z = zco(r*exp(CB(0,1)*th))
    zr,gam,gamp,nit,conv,np = gamma_reduce(z)
    conv || (global nbad += 1)
    gamp[1] == 1 || (global nmem += 1)
    # gamma . zr == z  (numeric orbit error)
    global maxerr = max(maxerr, abs(mob(gam, zr) - z))
    # idempotence
    zr2,_,_,_,_,_ = gamma_reduce(zr)
    abs(zr2 - zr) < 1e-40 || (global nidem += 1)
end
put("G3f non-convergent reductions / $ntest", nbad)
put("G3b exact membership failures (gamma_perm[1]!=1)", nmem)
put("G3a idempotence failures", nidem)
put("G3b max |gamma.z_red - z|", Float64(maxerr))
function max_reduced_absw(ntrial)
    m = BF(0); Random.seed!(99)
    for _ in 1:ntrial
        r = BF(0.3) + BF(rand())*BF("0.69"); th = 2*PI_BF*BF(rand())
        zr,_,_,_,_,_ = gamma_reduce(zco(r*exp(CB(0,1)*th)))
        m = max(m, abs(wco(zr)))
    end
    m
end
put("G3e max |w| of reduced points - rho (<=0)", Float64(max_reduced_absw(200) - RHO_CLOSED))
# FD inradius: min over the 14 side midpoints
sides = [ (fd_vertices()[i], fd_vertices()[mod1(i+1,2*DEG)]) for i in 1:2*DEG ]
put("FD inradius |w| (min over 14 edge midpoints)", Float64(minimum(abs(wco((a+b)/2)) for (a,b) in sides)))

println(); println("="^78); println("N(D) cost table"); println("="^78)
NofD(D) = ceil(Int, D*log(BF(10))/(-log(RHO_CLOSED)))
for D in [10,15,20,25,30,40]
    put("N(D=$D)", NofD(D))
end
O["rho_closed"] = string(RHO_CLOSED)
O["rho_vertices"] = string(rv)
O["rho_boundary"] = string(bmax)
O["rho_random_lower"] = string(mx)
O["N_of_D"] = Dict(string(D) => NofD(D) for D in [10,15,20,25,30,40])
O["sigma_a"] = sigma_a; O["sigma_b"] = sigma_b; O["sigma_c"] = sigma_c
O["KEXP"] = KEXP
O["fd_inradius_w"] = string(minimum(abs(wco((a+b)/2)) for (a,b) in sides))
open(joinpath(@__DIR__,"pilot2_ben3_c_gates_out.json"),"w") do io
    JSON3.pretty(io, O)
end
println("\nwrote pilot2_ben3_c_gates_out.json")
