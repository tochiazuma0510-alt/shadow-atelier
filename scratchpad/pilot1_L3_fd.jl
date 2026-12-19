# PILOT-1 ben1 -- L3: fundamental domain for Gamma as 9 copies of T_Delta.
# Builds g_i in PSL(2,R) (i=1..9, g_1=I) via BFS on the coset action (from G1-b:
# sigma_0=lam1(order7), sigma_1=lam2(order2), sigma_inf=lam3(order3),
# compose = left_to_right GAP-native i^(ab)=(i^a)^b), combined with L1's delta_0/1/inf
# (orientation/sign variant (ang_sign,e0,e1,einf)=(1,-1,1,-1), found+gated in pilot1_L1_triangle.jl).
using Nemo

prec = 200
CC = AcbField(prec)
RR = ArbField(prec)
piR = const_pi(RR)

function kmat(theta)
    c = cos(CC(theta/2)); s = sin(CC(theta/2))
    return matrix(CC, 2, 2, [c, s, -s, c])
end
function scale_mat(y)
    sy = sqrt(CC(y))
    return matrix(CC, 2, 2, [sy, CC(0), CC(0), 1/sy])
end
function mobius_apply(M, z)
    a=M[1,1]; b=M[1,2]; c=M[2,1]; d=M[2,2]
    return (a*z+b)/(c*z+d)
end

a_ord,b_ord,c_ord = 7,2,3
A0=piR/a_ord; A1=piR/b_ord; Ainf=piR/c_ord
cosh_s0inf = (cos(A0)*cos(Ainf)+cos(A1))/(sin(A0)*sin(Ainf))
cosh_s1inf = (cos(A1)*cos(Ainf)+cos(A0))/(sin(A1)*sin(Ainf))
s0inf = acosh(cosh_s0inf); s1inf = acosh(cosh_s1inf)
y0 = exp(s0inf); y1 = exp(s1inf)

# frozen variant from G-2 (found: ang_sign=1, e0=-1, e1=1, einf=-1)
ang_sign,e0,e1,einf = 1,-1,1,-1
g0 = scale_mat(y0)
g1 = kmat(ang_sign*piR/c_ord) * scale_mat(y1)
delta_inf = kmat(einf*2*piR/c_ord)
delta_0   = g0 * kmat(e0*2*piR/a_ord) * inv(g0)
delta_1   = g1 * kmat(e1*2*piR/b_ord) * inv(g1)

Pinf = CC(0,1)
P0   = CC(0,1)*y0
P1   = mobius_apply(g1, CC(0,1))
println("Pinf=",Pinf,"  P0=",P0,"  P1=",P1)
println("sanity: delta_inf*delta_1*delta_0 ~ I ? ", delta_inf*delta_1*delta_0)

# --- read the G1-b permutations (lam1=order7,lam2=order2,lam3=order3) ---
using JSON3
g1json = JSON3.read(read("scratchpad/pilot1_g1_export.json", String))
lam1 = Int.(g1json.lam1)  # 1-based image array, lam1[i] = i^lam1
lam2 = Int.(g1json.lam2)
lam3 = Int.(g1json.lam3)
println("lam1=",lam1,"  lam2=",lam2,"  lam3=",lam3)

# sigma_0 := lam1, sigma_1 := lam2, sigma_inf := lam3  (branch=[1,2,3], compose=left_to_right)
sigma0, sigma1, sigmainf = lam1, lam2, lam3

# BFS over cosets 1..9: g_1 = I, edges via (generator perm, generator matrix) pairs
Id2 = matrix(CC,2,2,[CC(1),CC(0),CC(0),CC(1)])
gmat = Vector{Any}(undef,9); gmat[1] = Id2
visited = falses(9); visited[1] = true
gens = [(sigma0, delta_0, "delta_0"), (sigma1, delta_1, "delta_1"), (sigmainf, delta_inf, "delta_inf")]
queue = [1]
edges_used = String[]
while !isempty(queue)
    i = popfirst!(queue)
    for (perm, mat, name) in gens
        j = perm[i]
        if !visited[j]
            visited[j] = true
            gmat[j] = gmat[i]*mat
            push!(edges_used, "coset $i --$name--> coset $j")
            push!(queue, j)
        end
    end
end
println("\nBFS spanning tree edges:")
for e in edges_used; println("  ",e); end
println("all 9 cosets visited ? ", all(visited))

# export g_i matrices + copy vertex images for L4 use
open("scratchpad/pilot1_L3_export.txt","w") do io
    for i in 1:9
        println(io, "g[$i] = ", gmat[i])
        println(io, "  copy $i vertices: Pinf_i=", mobius_apply(gmat[i],Pinf),
                     "  P0_i=", mobius_apply(gmat[i],P0), "  P1_i=", mobius_apply(gmat[i],P1))
    end
end
println("\nexported: scratchpad/pilot1_L3_export.txt")
println("DONE")
