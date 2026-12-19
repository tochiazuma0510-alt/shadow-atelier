# PILOT-2 ben1 -- L1' (Delta(9,9,9) generator matrices) + L3' (kite FD, 9-copy "flower"
# fundamental domain for Gamma', exact rho).  Gates G-2' a..e and G-3'-e.
#
# spec = scratchpad/pilot2_spec_v1.md v1.1 (sha16 1ff1b9713d2d9207), ruling 1800.
# Arithmetic: Nemo/Arb ball arithmetic at 512 bits (spec floor 150 bits).
#
# Conventions (frozen, spec sec.1.3/1.4):
#   engine kite vertices  z_a = i (order a), z_b = t*i (order b), z_c = x+iy (order c),
#                         z_c* = -x+iy (mirror).
#   expansion point       p := z_a = i, the fixed point of delta_a  ( <-> sigma_0 = lam1 )
#   series variable       w(z) = (z-p)/(z-conj(p))
#   matrix relator        delta_c * delta_b * delta_a = +-I     ( <-> lam3*lam2*lam1 = id )
#
# Engine kite formula (BelyiEngine Code/triangle.m L503-565, as ported in PILOT-1
# scratchpad/pilot1_ben2_kite.jl -- reused unchanged, only (a,b,c) differ):
#   l := (cos(pi/a)cos(pi/b)+cos(pi/c)) / (sin(pi/a)sin(pi/b))
#   t := l + sqrt(l^2-1)
#   x := (t^2-1) / (2*(cot(pi/a)+t*cot(pi/b)))
#   y := sqrt(csc(pi/a)^2 - (x-cot(pi/a))^2)

using Nemo, JSON3

const PREC = 512
const CC = AcbField(PREC)
const RR = ArbField(PREC)
const piR = const_pi(RR)
const TOL = RR(10)^(-100)

kmat(th) = (c = cos(CC(th/2)); s = sin(CC(th/2)); matrix(CC,2,2,[c,s,-s,c]))
scalemat(y) = (sy = sqrt(CC(y)); matrix(CC,2,2,[sy,CC(0),CC(0),1/sy]))
# z -> y*z + x  (maps i to x + i*y)
affmat(x,y) = (sy = sqrt(CC(y)); matrix(CC,2,2,[sy, CC(x)/sy, CC(0), 1/sy]))
mob(M,z) = (M[1,1]*z + M[1,2])/(M[2,1]*z + M[2,2])
minv(M) = (d = M[1,1]*M[2,2]-M[1,2]*M[2,1]; matrix(CC,2,2,[M[2,2]/d, -M[1,2]/d, -M[2,1]/d, M[1,1]/d]))
powm(M,n) = (R = matrix(CC,2,2,[CC(1),CC(0),CC(0),CC(1)]); for _ in 1:n; R = R*M; end; R)
near_pm_id(M; tol=TOL) = begin
    a,b,c,d = M[1,1],M[1,2],M[2,1],M[2,2]
    p = abs(a-1)<tol && abs(b)<tol && abs(c)<tol && abs(d-1)<tol
    m = abs(a+1)<tol && abs(b)<tol && abs(c)<tol && abs(d+1)<tol
    p || m
end
coshdist(z1,z2) = 1 + abs(z1-z2)^2/(2*imag(z1)*imag(z2))
hdist(z1,z2) = acosh(coshdist(z1,z2))
wcoord(p,z) = (z-p)/(z-conj(p))

# ---------------------------------------------------------------- kite formula
function kite(a,b,c)
    A = piR/a; B = piR/b; C = piR/c
    l = (cos(A)*cos(B) + cos(C))/(sin(A)*sin(B))
    t = l + sqrt(l^2 - 1)
    cotA = cos(A)/sin(A); cotB = cos(B)/sin(B); cscA = 1/sin(A)
    x = (t^2-1)/(2*(cotA + t*cotB))
    y = sqrt(cscA^2 - (x-cotA)^2)
    (l,t,x,y)
end

println("=== PILOT-2 ben1 / L1'-L3' (Nemo/Arb, prec=", PREC, " bits) ===")

# ---------------------------------------------------------------- [G2'-c ext] formula calibration
println("\n--- [G2'-c ext] kite-formula calibration over several (a,b,c) ---")
# (i) PILOT-1's frozen mu: engine labels (3,7,2)
(l0,t0,x0,y0) = kite(3,7,2)
println("CAL_372_l= ", l0)
println("CAL_372_t= ", t0, "   (PILOT-1 ben2 frozen mu = 1.86017...)")
println("CAL_372_vs_1.86018_within_1e-5= ", abs(t0-RR("1.86018")) < RR(10)^(-5))
println("CAL_372_vs_1.86017_within_1e-5= ", abs(t0-RR("1.86017")) < RR(10)^(-5))
println("CAL_372_vs_spec_printed_1.860173_within_1e-6= ", abs(t0-RR("1.860173")) < RR(10)^(-6))
# (ii) two further arithmetic triples from spec sec.3.3.2 (elastic overgroups of Delta(9,9,9))
for tri in [(3,3,9),(2,9,18),(9,9,9)]
    (l,t,x,y) = kite(tri...)
    # independent law-of-cosines check: side (z_a,z_b) is opposite the angle at z_c
    lc = (cos(piR/tri[1])*cos(piR/tri[2]) + cos(piR/tri[3]))/(sin(piR/tri[1])*sin(piR/tri[2]))
    println("CAL_", tri[1], "_", tri[2], "_", tri[3],
            "  l= ", l, "  t= ", t, "  x= ", x, "  y= ", y,
            "  law_of_cosines_agrees= ", abs(l-lc) < TOL)
end

# ---------------------------------------------------------------- target (9,9,9)
const A_ORD, B_ORD, C_ORD = 9, 9, 9
(l9,t9,x9,y9) = kite(A_ORD,B_ORD,C_ORD)
const z_a = CC(0,1)
const z_b = CC(0,1)*t9
const z_c = CC(x9,y9)
const z_cs = CC(-x9,y9)
const KITE = [z_a, z_c, z_b, z_cs]
const p = z_a

println("\n--- L1'/L3' target (9,9,9) constants ---")
println("COSH_D= ", l9)
println("T= ", t9)
println("X= ", x9, "   Y= ", y9)
println("D= ", acosh(l9))
# exact closed forms derived in ben1 (equilateral (n,n,n)):  cosh d = cos(pi/n)/(1-cos(pi/n)),
# rho = |w(z_b)| = tanh(d/2) = sqrt(2 cos(pi/n) - 1)
cpn = cos(piR/9)
l_closed = cpn/(1-cpn)
rho_closed = sqrt(2*cpn - 1)
println("COSH_D_CLOSED_FORM= ", l_closed, "   AGREES= ", abs(l9-l_closed) < TOL)
w_zb = wcoord(p, z_b)
println("ABS_W_ZB= ", abs(w_zb))
println("ABS_W_ZB_EQ_(t-1)/(t+1)= ", abs(abs(w_zb) - (t9-1)/(t9+1)) < TOL)
println("RHO_CLOSED_FORM_sqrt(2cos(pi/9)-1)= ", rho_closed,
        "   AGREES= ", abs(abs(w_zb) - rho_closed) < TOL)

# spec calibration values (spec sec.4.1(a) / ben1 dispatch brief) -- machine comparison
println("SPEC_CAL_coshd_15.58172_within_1e-5= ", abs(l9 - RR("15.58172")) < RR(10)^(-5))
println("SPEC_CAL_coshd_15.58166_within_1e-5= ", abs(l9 - RR("15.58166")) < RR(10)^(-5))
println("SPEC_CAL_t_31.1313_within_1e-4= ", abs(t9 - RR("31.1313")) < RR(10)^(-4))
println("SPEC_CAL_absw_0.93776_within_1e-5= ", abs(abs(w_zb) - RR("0.93776")) < RR(10)^(-5))

# ---------------------------------------------------------------- kite geometry checks
println("\n--- kite geometry (independent of the engine formula) ---")
d_ab = hdist(z_a,z_b); d_ac = hdist(z_a,z_c); d_bc = hdist(z_b,z_c)
println("DIST_ab= ", d_ab, "  DIST_ac= ", d_ac, "  DIST_bc= ", d_bc)
println("EQUILATERAL= ", abs(d_ab-d_ac) < RR(10)^(-90) && abs(d_ab-d_bc) < RR(10)^(-90))
println("COSH_DIST_ab_EQ_l= ", abs(coshdist(z_a,z_b) - l9) < TOL)
# angles of the triangle from the hyperbolic law of cosines
angle_from(sa,sb,sc) = acos((cosh(sb)*cosh(sc) - cosh(sa))/(sinh(sb)*sinh(sc)))
al = angle_from(d_bc,d_ab,d_ac); be = angle_from(d_ac,d_ab,d_bc); ga = angle_from(d_ab,d_ac,d_bc)
println("ANGLE_at_za= ", al, "  ANGLE_at_zb= ", be, "  ANGLE_at_zc= ", ga, "  pi/9= ", piR/9)
println("ALL_ANGLES_pi_over_9= ",
        abs(al-piR/9) < RR(10)^(-80) && abs(be-piR/9) < RR(10)^(-80) && abs(ga-piR/9) < RR(10)^(-80))

# ---------------------------------------------------------------- generators + sign search
Id2 = matrix(CC,2,2,[CC(1),CC(0),CC(0),CC(1)])
Ab = scalemat(t9)                 # i -> t*i
Ac = affmat(x9, y9)               # i -> x + i*y
Acs = affmat(-x9, y9)             # i -> -x + i*y
println("\n--- generator placement check ---")
println("Ab(i)=z_b= ", abs(mob(Ab,CC(0,1)) - z_b) < TOL)
println("Ac(i)=z_c= ", abs(mob(Ac,CC(0,1)) - z_c) < TOL)

function search_variant()
    for mirror in (false,true), ea in (1,-1), eb in (1,-1), ec in (1,-1)
        Acx = mirror ? Acs : Ac
        da = kmat(RR(ea)*2*piR/A_ORD)
        db = Ab  * kmat(RR(eb)*2*piR/B_ORD) * minv(Ab)
        dc = Acx * kmat(RR(ec)*2*piR/C_ORD) * minv(Acx)
        if near_pm_id(dc*db*da)
            return (mirror,ea,eb,ec), da, db, dc, Acx
        end
    end
    return nothing,nothing,nothing,nothing,nothing
end
variant, delta_a, delta_b, delta_c, Acused = search_variant()
println("VARIANT_(mirror,ea,eb,ec)= ", variant)
if variant === nothing
    error("no orientation variant satisfies delta_c*delta_b*delta_a = +-I")
end
zc_used = mob(Acused, CC(0,1))
println("Z_C_USED= ", zc_used)

# ---------------------------------------------------------------- G-2' gates
println("\n=== G-2' gates ===")
g2a = near_pm_id(powm(delta_a,9)) && near_pm_id(powm(delta_b,9)) && near_pm_id(powm(delta_c,9))
g2a_lower = !near_pm_id(powm(delta_a,3)) && !near_pm_id(powm(delta_b,3)) && !near_pm_id(powm(delta_c,3))
println("[G2'-a] delta^9 = +-I : ", g2a, "   (and delta^3 != +-I : ", g2a_lower, ")")
g2b = near_pm_id(delta_c*delta_b*delta_a)
println("[G2'-b] delta_c*delta_b*delta_a = +-I : ", g2b)
tra = delta_a[1,1]+delta_a[2,2]; trb = delta_b[1,1]+delta_b[2,2]; trc = delta_c[1,1]+delta_c[2,2]
trex = 2*cos(piR/9)
g2c = abs(abs(real(tra))-trex) < TOL && abs(abs(real(trb))-trex) < TOL && abs(abs(real(trc))-trex) < TOL
println("[G2'-c] |trace| = 2cos(pi/9) = ", trex, " : ", g2c)
println("        traces = ", real(tra), " , ", real(trb), " , ", real(trc))
tri_area = piR*(1 - RR(1)/A_ORD - RR(1)/B_ORD - RR(1)/C_ORD)
kite_area = 2*tri_area
g2d = abs(tri_area - 2*piR/3) < TOL && abs(kite_area - 4*piR/3) < TOL
println("[G2'-d] triangle area = ", tri_area, " (= 2pi/3), kite = ", kite_area, " (= 4pi/3) : ", g2d)
g2e = abs(abs(w_zb) - (t9-1)/(t9+1)) < TOL && abs(t9 - exp(acosh(l9))) < RR(10)^(-90)
println("[G2'-e] |w(z_b)| = (t-1)/(t+1) = ", abs(w_zb), " and t = e^d : ", g2e)

# ---------------------------------------------------------------- L3': the flower FD
println("\n=== L3' fundamental domain for Gamma' = 9-copy flower around p = z_a ===")
gexp = JSON3.read(read(joinpath(@__DIR__,"pilot2_ben1_g1_export.json"), String))
sigma_a = Int.(gexp.sigma_a); sigma_b = Int.(gexp.sigma_b); sigma_c = Int.(gexp.sigma_c)
kexp = Int.(gexp.transversal_exponents)
println("SIGMA_A= ", sigma_a, "  TRANSVERSAL_EXPONENTS= ", kexp)
# transversal g_j = delta_a^{k_j}: check 1^{sigma_a^{k_j}} = j
function permpow(pm,k); q = collect(1:9); for _ in 1:k; q = [pm[q[i]] for i in 1:9]; end; q; end
println("TRANSVERSAL_VERIFIED= ", all(permpow(sigma_a,kexp[j])[1] == j for j in 1:9))

gmat = [powm(delta_a, kexp[j]) for j in 1:9]
copies = [[mob(gmat[j], v) for v in KITE] for j in 1:9]
# rho over ALL vertices of ALL 9 copies (the max of |w| over a convex polygon is at a vertex)
allv = vcat(copies...)
absw = [abs(wcoord(p, v)) for v in allv]
rho_vertices = maximum(absw)
println("N_VERTEX_IMAGES= ", length(allv))
println("RHO_FROM_VERTICES= ", rho_vertices)
println("RHO_EQ_ABS_W_ZB= ", abs(rho_vertices - abs(w_zb)) < RR(10)^(-90))
println("VERTEX_ABS_W_DISTINCT_VALUES(rounded 1e-12)= ",
        length(unique([round(Float64(a), digits=12) for a in absw])))
println("VERTEX_ABS_W_VALUES= ", sort(unique([round(Float64(a), digits=12) for a in absw])))
# the 9 copies must tile a full turn at p: kite angle at z_a is 2*pi/9 and delta_a rotates by 2*pi/9
println("DELTA_A_ROTATION_ANGLE_over_2pi= ", 1//9,
        "  (kite angle at z_a = 2*pi/", A_ORD, ")")
println("DELTA_A_MAPS_ZC_TO_ZCSTAR_or_back= ",
        abs(mob(delta_a, z_c) - z_cs) < RR(10)^(-90) || abs(mob(delta_a, z_cs) - z_c) < RR(10)^(-90))

# [G3'-e] area
area_fd = 9*kite_area
g3e = abs(area_fd - 12*piR) < TOL
println("[G3'-e] area(FD) = 9 * 4pi/3 = ", area_fd, "  vs Gauss-Bonnet 2pi(2g-2) = ", 12*piR,
        "  : ", g3e)
# independent Gauss-Bonnet for the flower as an 18-gon with all angles 2pi/9
area_18gon = (18-2)*piR - 18*(2*piR/9)
println("        18-gon formula (16pi - 18*2pi/9) = ", area_18gon,
        "  AGREES= ", abs(area_18gon - area_fd) < TOL)

# ---------------------------------------------------------------- cost model
println("\n=== [G3'-rho] cost model from the measured rho ===")
lnrho = log(rho_vertices)
for D in [15,20,25,30]
    Nd = RR(D)*log(RR(10))/(-lnrho)
    println("N(D=", D, ")= ", Float64(Nd), "  -> ceil = ", Int(ceil(Float64(Nd))))
end

# ---------------------------------------------------------------- export for L4'
open(joinpath(@__DIR__,"pilot2_ben1_L1L3_out.json"),"w") do io
    JSON3.pretty(io, Dict(
        "schema" => "pilot2-ben1-L1L3/v1",
        "prec_bits" => PREC,
        "orders" => [A_ORD,B_ORD,C_ORD],
        "variant" => string(variant),
        "l_cosh_d" => string(l9), "t" => string(t9),
        "x" => string(x9), "y" => string(y9),
        "abs_w_zb" => string(abs(w_zb)),
        "rho_vertices" => string(rho_vertices),
        "rho_closed_form" => string(rho_closed),
        "kite_area" => string(kite_area), "fd_area" => string(area_fd),
        "gates" => Dict("G2a"=>g2a,"G2b"=>g2b,"G2c"=>g2c,"G2d"=>g2d,"G2e"=>g2e,"G3e"=>g3e),
        "transversal_exponents" => kexp,
        "sigma_a" => sigma_a, "sigma_b" => sigma_b, "sigma_c" => sigma_c))
end
println("\nEXPORTED= scratchpad/pilot2_ben1_L1L3_out.json")
println("DONE")
