# PILOT-1 ben2 step 2 -- L4 (FD reduction) + G-3 (6 sub-gates), using the corrected
# kite FD (pilot1_ben2_kite.jl) and the 9 coset matrices g_i (BFS, pilot1_L3_fd.jl).
#
# L4 algorithm: greedy nearest-translate reduction. Maintain accumulated h in Delta
# (word in delta_0^+-1, delta_1^+-1, delta_inf^+-1). At each step, among the 6
# neighbor moves, accept the one that most decreases hyperbolic distance from the
# candidate point to a fixed interior basepoint w0 of V. Stop at a local minimum
# or iteration cap. This is a standard nearest-translate / Dirichlet-style reduction.
using Nemo, JSON3
prec = 200
CC = AcbField(prec); RR = ArbField(prec); piR = const_pi(RR)

function kmat(theta); c=cos(CC(theta/2)); s=sin(CC(theta/2)); return matrix(CC,2,2,[c,s,-s,c]); end
function scale_mat(y); sy=sqrt(CC(y)); return matrix(CC,2,2,[sy,CC(0),CC(0),1/sy]); end
function mobius_apply(M,z); a=M[1,1];b=M[1,2];c=M[2,1];d=M[2,2]; return (a*z+b)/(c*z+d); end
function hyp_dist(z1,z2)
    num = abs(z1-z2)^2
    den = 2*imag(z1)*imag(z2)
    return acosh(1 + num/den)
end
function mat_inv_apply(M,z); return mobius_apply(inv(M), z); end
function pts_equal(z1,z2; tol=RR(10)^(-20))
    # acosh(1+eps) has a branch-point singularity at eps=0 (Arb ball blows up to nan),
    # so use plain Euclidean comparison for "are these the same reduced point" tests.
    return abs(real(z1)-real(z2)) < tol && abs(imag(z1)-imag(z2)) < tol
end

# --- rebuild delta_0/delta_1/delta_inf (ben1 variant) and kite V (ben2 step1) ---
a_ord,b_ord,c_ord = 7,2,3
A0=piR/a_ord; A1=piR/b_ord; Ainf=piR/c_ord
cosh_s0inf = (cos(A0)*cos(Ainf)+cos(A1))/(sin(A0)*sin(Ainf))
cosh_s1inf = (cos(A1)*cos(Ainf)+cos(A0))/(sin(A1)*sin(Ainf))
s0inf = acosh(cosh_s0inf); s1inf = acosh(cosh_s1inf)
y0 = exp(s0inf); y1 = exp(s1inf)
ang_sign,e0,e1,einf = 1,-1,1,-1
g0 = scale_mat(y0)
g1 = kmat(ang_sign*piR/c_ord) * scale_mat(y1)
delta_inf = kmat(einf*2*piR/c_ord)
delta_0   = g0 * kmat(e0*2*piR/a_ord) * inv(g0)
delta_1   = g1 * kmat(e1*2*piR/b_ord) * inv(g1)
Id2 = matrix(CC,2,2,[CC(1),CC(0),CC(0),CC(1)])

a_eng,b_eng,c_eng = 3,7,2
Aeng=piR/a_eng; Beng=piR/b_eng; Ceng=piR/c_eng
l = (cos(Aeng)*cos(Beng)+cos(Ceng))/(sin(Aeng)*sin(Beng))
t = l + sqrt(l^2-1)
cotA = cos(Aeng)/sin(Aeng); cotB = cos(Beng)/sin(Beng); cscA = 1/sin(Aeng)
x = (t^2-1)/(2*(cotA+t*cotB))
y = sqrt(cscA^2 - (x-cotA)^2)
V = [CC(0,1), CC(x,y), CC(0,1)*t, CC(-x,y)]
w0 = sum(V)/4   # interior test basepoint (arithmetic mean of vertices, heuristic center)
println("w0 = ", w0)

# --- coset BFS (rebuild, same as pilot1_L3_fd.jl) ---
g1json = JSON3.read(read("scratchpad/pilot1_g1_export.json", String))
lam1 = Int.(g1json.lam1); lam2 = Int.(g1json.lam2); lam3 = Int.(g1json.lam3)
sigma0, sigma1, sigmainf = lam1, lam2, lam3
gmat = Vector{Any}(undef,9); gmat[1]=Id2
visited = falses(9); visited[1]=true
gens_perm = [(sigma0,delta_0,"delta_0"),(sigma1,delta_1,"delta_1"),(sigmainf,delta_inf,"delta_inf")]
queue=[1]
while !isempty(queue)
    i = popfirst!(queue)
    for (perm,mat,name) in gens_perm
        j = perm[i]
        if !visited[j]
            visited[j]=true; gmat[j]=gmat[i]*mat; push!(queue,j)
        end
    end
end
println("coset copies built: ", all(visited))

# --- the 6 neighbor moves (generator, inverse-flag, name) ---
moves = [(delta_0,"delta_0"), (inv(delta_0),"delta_0^-1"),
         (delta_1,"delta_1"), (inv(delta_1),"delta_1^-1"),
         (delta_inf,"delta_inf"), (inv(delta_inf),"delta_inf^-1")]

function reduce_point(z; maxiter=60)
    h = Id2   # accumulated transform (word in Delta), current candidate w = h^-1 * z
    w = z
    d_cur = hyp_dist(w, w0)
    niter = 0
    while niter < maxiter
        niter += 1
        best_d = d_cur; best_move = nothing; best_w = w
        for (g,name) in moves
            wcand = mat_inv_apply(g, w)   # g^-1 * w
            dcand = hyp_dist(wcand, w0)
            if dcand < best_d - RR(10)^(-25)
                best_d = dcand; best_move = (g,name); best_w = wcand
            end
        end
        if best_move === nothing
            return (w, h, niter, true)   # local min reached
        else
            h = h*best_move[1]
            w = best_w
            d_cur = best_d
        end
    end
    return (w, h, niter, false)  # did not converge within maxiter
end

println("\n=== G3-a: idempotency ===")
test_pts = [CC(0.3,1.5), CC(-0.7,0.9), CC(1.2,2.1), CC(0.0,3.0), CC(-1.5,0.6)]
function run_g3a()
    ok_all = true
    for z in test_pts
        w1,h1,n1,conv1 = reduce_point(z)
        w2,h2,n2,conv2 = reduce_point(w1)
        ok = pts_equal(w1,w2)
        ok_all = ok_all && ok && conv1 && conv2
        println("  z=",z,"  conv1=",conv1," niter1=",n1,"  w1=",w1,"  reduce(w1)=",w2,"  idempotent~ok=",ok)
    end
    return ok_all
end
g3a_ok = run_g3a()
println("[G3-a] PASS : ", g3a_ok)

println("\n=== G3-f: termination ===")
function run_g3f()
    ok_all = true
    for z in test_pts
        w,h,n,conv = reduce_point(z)
        ok_all = ok_all && conv
    end
    return ok_all
end
g3f_ok = run_g3f()
println("[G3-f] PASS (all sample points converged within maxiter) : ", g3f_ok)

println("\n=== G3-c: Gamma-invariance (using sample Gamma elements = words fixing coset 1) ===")
# search short words in delta_0/delta_1/delta_inf whose permutation action fixes coset 1 (i.e. in Gamma)
function invperm(p); q=similar(p); for i in 1:length(p); q[p[i]]=i; end; return q; end
wordgens = [(delta_0,sigma0,"d0"),(inv(delta_0),invperm(sigma0),"d0i"),
            (delta_1,sigma1,"d1"),(inv(delta_1),invperm(sigma1),"d1i"),
            (delta_inf,sigmainf,"dinf"),(inv(delta_inf),invperm(sigmainf),"dinfi")]
gamma_samples = []
# BFS over words up to length 4 in the 6 generators, collect those with perm(1)=1, nontrivial matrix
function bfs_gamma(maxlen)
    found = []
    frontier = [(Id2, collect(1:9), "")]
    for len in 1:maxlen
        newfrontier = []
        for (M,perm,word) in frontier
            for (g,gp,name) in wordgens
                M2 = M*g
                perm2 = [gp[perm[i]] for i in 1:9]
                word2 = word*"."*name
                push!(newfrontier, (M2,perm2,word2))
                if perm2[1]==1 && length(word2)>0
                    push!(found, (M2,word2))
                end
            end
        end
        frontier = newfrontier
    end
    return found
end
gam_raw = bfs_gamma(3)
function is_near_pm_id(M; tol=RR(10)^(-20))
    a=M[1,1];b=M[1,2];c=M[2,1];d=M[2,2]
    p = abs(real(a)-1)<tol && abs(real(b))<tol && abs(real(c))<tol && abs(real(d)-1)<tol
    m = abs(real(a)+1)<tol && abs(real(b))<tol && abs(real(c))<tol && abs(real(d)+1)<tol
    return p||m
end
gam = [(M,w) for (M,w) in gam_raw if !is_near_pm_id(M)]
println("candidate Gamma words (perm fixes coset 1) found at length<=3 : ", length(gam_raw),
        "  (nontrivial, not +-I, after filtering) : ", length(gam))
function run_g3c(gam)
    if length(gam) < 1
        println("  NO length<=3 Gamma word found -- G3-c not testable this pass")
        return false
    end
    Mg, wname = gam[1]
    println("  using gamma = word '", wname, "'")
    ok_all = true
    for z in test_pts
        w1,_,_,c1 = reduce_point(z)
        zg = mobius_apply(Mg, z)
        w2,_,_,c2 = reduce_point(zg)
        ok = pts_equal(w1,w2; tol=RR(10)^(-15))
        ok_all = ok_all && ok
        println("  z=",z,"  reduce(z)=",w1,"  reduce(gamma.z)=",w2,"  same-copy~ok=",ok)
    end
    return ok_all
end
g3c_ok = run_g3c(gam)
println("[G3-c] PASS : ", g3c_ok)

println("\n=== G3-b: containment (WEAKENED proxy -- distance bound, not exact polygon side-test) ===")
vertex_dists = [hyp_dist(v,w0) for v in V]
rmax = maximum(vertex_dists)
println("max distance from w0 to a kite vertex : ", rmax)
function run_g3b()
    ok_all = true
    for z in test_pts
        w,h,n,conv = reduce_point(z)
        dw = hyp_dist(w,w0)
        ok = dw <= rmax*RR("1.05")   # 5% slack for the fact that this is a circumradius bound, not the true polygon
        ok_all = ok_all && ok
        println("  z=",z,"  reduce(z) dist to w0=",dw,"  <= 1.05*rmax=",rmax*RR("1.05"),"  ok=",ok)
    end
    return ok_all
end
g3b_ok = run_g3b()
println("[G3-b] PASS (WEAK proxy test only -- see note) : ", g3b_ok)
println("NOTE: this is NOT the spec's exact 'point-in-triangle/kite inclusion test' -- it only checks the")
println("reduced point lies within a distance bound (circumradius from w0, +5% slack). A false PASS is possible")
println("(a point outside V could still be within this radius); a genuine geodesic-side polygon test was not")
println("implemented this pass. Reported honestly as a proxy, not a full G3-b pass.")

println("\n=== G3-e: area check (heuristic, single-kite area vs 9x expected) ===")
kite_area = 2*piR*(1 - RR(1)/a_eng - RR(1)/b_eng - RR(1)/c_eng)  # 2x triangle area (kite = 2 triangles)
expect_total = 9*kite_area
println("single kite area (2x triangle) = ", kite_area, "   9x = ", expect_total)
println("(no independent numeric-integration area computation implemented this pass -- reported as formula-based only, not machine-integrated)")

println("\n=== overall G-3 (this pass) ===")
println("G3-a(idempotency)=",g3a_ok,"  G3-c(Gamma-invariance, partial)=",g3c_ok,"  G3-f(termination)=",g3f_ok)
println("G3-b(containment/point-in-kite test),G3-d(edge-pairing closure),G3-e(area, machine-integrated) : NOT IMPLEMENTED this pass")

println("\nDONE")
