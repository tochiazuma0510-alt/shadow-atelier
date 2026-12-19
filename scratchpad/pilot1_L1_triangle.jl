# PILOT-1 ben1 -- L1: explicit PSL(2,R) generator matrices for Delta(7,2,3),
# via AcbField (Nemo). G-2 gate checks included.
#
# Convention (frozen, matches spec section 1 receipt fields):
#   coset_action = "right"          (Gamma \ Delta, right cosets)
#   perm_compose = "left_to_right"  (i^(ab) = (i^a)^b, GAP-native; G1-b found this
#                                     convention works with branch=[1,2,3] i.e.
#                                     sigma_0=lam1(order7), sigma_1=lam2(order2), sigma_inf=lam3(order3))
#   series_variable / expansion_point / series_precision -- declared in L1 but used from L5 on
#   normalization -- deferred to G-5 (post-hoc Mobius search, spec section 4.5/G-5)
#   field_of_moduli = "Q" (pilot)
#
# Standard hyperbolic-triangle-group construction:
#   - order-3 generator delta_inf fixes i (elliptic rotation matrix k_theta)
#   - place P0, P1 at hyperbolic distances (law of cosines) from i, along rays
#     separated by angle pi/3 (= angle of triangle at Pinf)
#   - delta_0, delta_1 built by conjugating k_{2pi/7}, k_{pi} (order 2) to those points
#   - verify delta_inf*delta_1*delta_0 = +-I  (G-2-b), orders (G-2-a), traces (G-2-c), area (G-2-d)

using Nemo

prec = 200
CC = AcbField(prec)
RR = ArbField(prec)

piR = const_pi(RR)

function kmat(theta)
    # elliptic rotation matrix fixing i, true rotation angle theta (PSL(2,R) convention)
    c = cos(CC(theta/2))
    s = sin(CC(theta/2))
    return matrix(CC, 2, 2, [c, s, -s, c])
end

function scale_mat(y)
    # takes i -> i*y  (y real >0), as a PSL(2,R) matrix
    sy = sqrt(CC(y))
    return matrix(CC, 2, 2, [sy, CC(0), CC(0), 1/sy])
end

function mobius_apply(M, z)
    a = M[1,1]; b = M[1,2]; c = M[2,1]; d = M[2,2]
    return (a*z + b) / (c*z + d)
end

# --- angles ---
a_ord, b_ord, c_ord = 7, 2, 3   # delta_0 order 7, delta_1 order 2, delta_inf order 3
A0   = piR / a_ord
A1   = piR / b_ord
Ainf = piR / c_ord

println("angles: A0=pi/", a_ord, "  A1=pi/", b_ord, "  Ainf=pi/", c_ord)

# --- hyperbolic law of cosines: cosh(side opposite C) = (cosA cosB + cosC)/(sinA sinB) ---
# side s0inf opposite A1 (angle at P1):
cosh_s0inf = (cos(A0)*cos(Ainf) + cos(A1)) / (sin(A0)*sin(Ainf))
# side s1inf opposite A0 (angle at P0):
cosh_s1inf = (cos(A1)*cos(Ainf) + cos(A0)) / (sin(A1)*sin(Ainf))
# side s01 opposite Ainf (angle at Pinf), for a later cross-check
cosh_s01   = (cos(A0)*cos(A1) + cos(Ainf)) / (sin(A0)*sin(A1))

s0inf = acosh(cosh_s0inf)
s1inf = acosh(cosh_s1inf)
s01   = acosh(cosh_s01)
println("side lengths (hyperbolic): s(P0,Pinf)=", s0inf, "  s(P1,Pinf)=", s1inf, "  s(P0,P1)=", s01)

y0 = exp(s0inf)
y1 = exp(s1inf)

tol2 = RR(10)^(-30)
function near_pm_identity_early(M)
    a=M[1,1]; b=M[1,2]; c=M[2,1]; d=M[2,2]
    plus_ok  = abs(real(a)-1)<tol2 && abs(real(b))<tol2 && abs(real(c))<tol2 && abs(real(d)-1)<tol2
    minus_ok = abs(real(a)+1)<tol2 && abs(real(b))<tol2 && abs(real(c))<tol2 && abs(real(d)+1)<tol2
    return plus_ok || minus_ok
end

# geometric sign/orientation is not determined by the law-of-cosines alone (mirror image
# and rotation direction ambiguity). Search the small space of natural variants:
#   ang_sign in {+1,-1} : which side of Pinf the P1 ray is placed on
#   e0,e1,einf in {+1,-1} : rotation direction (generator vs its inverse) at each vertex
function search_variant()
    for ang_sign in (1,-1), e0 in (1,-1), e1 in (1,-1), einf in (1,-1)
        g0v = scale_mat(y0)
        g1v = kmat(ang_sign*piR/c_ord) * scale_mat(y1)
        dinf = kmat(einf*2*piR/c_ord)
        d0   = g0v * kmat(e0*2*piR/a_ord) * inv(g0v)
        d1   = g1v * kmat(e1*2*piR/b_ord) * inv(g1v)
        prodv = dinf*d1*d0
        if near_pm_identity_early(prodv)
            return (ang_sign,e0,e1,einf), d0, d1, dinf, g0v, g1v
        end
    end
    return nothing, nothing, nothing, nothing, nothing, nothing
end
found_variant, delta_0, delta_1, delta_inf, g0, g1 = search_variant()
println("\n=== orientation/sign search over (ang_sign,e0,e1,einf) ===")
println("variant found : ", found_variant)
if found_variant === nothing
    error("no sign/orientation variant reproduces delta_inf*delta_1*delta_0 ~ +-I -- geometric construction needs review")
end

println("\n=== G2-a: orders (projective, entries near +-I after 7/2/3 iterations) ===")
function powmat(M,n)
    R = M
    for i in 2:n
        R = R*M
    end
    return R
end
function near_pm_identity(M; tol=RR(10)^(-30))
    a=M[1,1]; b=M[1,2]; c=M[2,1]; d=M[2,2]
    plus_ok  = abs(real(a)-1)<tol && abs(real(b))<tol && abs(real(c))<tol && abs(real(d)-1)<tol
    minus_ok = abs(real(a)+1)<tol && abs(real(b))<tol && abs(real(c))<tol && abs(real(d)+1)<tol
    return plus_ok || minus_ok
end
p0_7 = powmat(delta_0,7)
p1_2 = powmat(delta_1,2)
pinf_3 = powmat(delta_inf,3)
g2a_0 = near_pm_identity(p0_7)
g2a_1 = near_pm_identity(p1_2)
g2a_inf = near_pm_identity(pinf_3)
println("delta_0^7 ~ +-I ? ", g2a_0)
println("delta_1^2 ~ +-I ? ", g2a_1)
println("delta_inf^3 ~ +-I ? ", g2a_inf)
g2a = g2a_0 && g2a_1 && g2a_inf
println("[G2-a] PASS : ", g2a)

println("\n=== G2-b: delta_inf*delta_1*delta_0 = +-I ===")
prod = delta_inf*delta_1*delta_0
println("product matrix = ", prod)
g2b = near_pm_identity(prod)
println("[G2-b] PASS : ", g2b)

println("\n=== G2-c: traces vs 2cos(pi/n) ===")
tr0 = delta_0[1,1]+delta_0[2,2]
tr1 = delta_1[1,1]+delta_1[2,2]
trinf = delta_inf[1,1]+delta_inf[2,2]
exp0 = 2*cos(piR/a_ord)
exp1 = 2*cos(piR/b_ord)
expinf = 2*cos(piR/c_ord)
println("trace(delta_0)=", tr0, "  expect 2cos(pi/7)=", exp0)
println("trace(delta_1)=", tr1, "  expect 2cos(pi/2)=", exp1)
println("trace(delta_inf)=", trinf, "  expect 2cos(pi/3)=", expinf)
g2c = abs(real(tr0)-exp0)<tol2 && abs(real(tr1)-exp1)<tol2 && abs(real(trinf)-expinf)<tol2
println("[G2-c] PASS : ", g2c)

println("\n=== G2-d: hyperbolic area of fundamental triangle ===")
area = piR*(1 - RR(1)/a_ord - RR(1)/b_ord - RR(1)/c_ord)
expected_area = piR/42
println("area = pi*(1-1/7-1/2-1/3) = ", area, "   expect pi/42 = ", expected_area)
g2d = abs(area-expected_area) < tol2
println("[G2-d] PASS : ", g2d)

println("\n=== overall G-2 ===")
println("G2-a=",g2a," G2-b=",g2b," G2-c=",g2c," G2-d=",g2d)

# export vertex/generator data for L3/L4 use
open("scratchpad/pilot1_L1_export.txt","w") do io
    println(io, "delta_0 = ", delta_0)
    println(io, "delta_1 = ", delta_1)
    println(io, "delta_inf = ", delta_inf)
    println(io, "P0 (i*y0) = ", CC(0,1)*y0)
    println(io, "P1 = ", mobius_apply(g1, CC(0,1)))
    println(io, "Pinf = i")
end
println("\nexported: scratchpad/pilot1_L1_export.txt")
println("DONE")
