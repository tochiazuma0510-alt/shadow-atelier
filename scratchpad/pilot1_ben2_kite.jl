# PILOT-1 ben2 step 1 -- rebuild L3 with the correct kite FD, per BelyiEngine_repo
# Code/triangle.m L503-565: V = [z_a, z_c, z_b, z_c*] (4-vertex kite), formula:
#   l := (cos(pi/a)cos(pi/b)+cos(pi/c)) / (sin(pi/a)sin(pi/b))
#   t := l + sqrt(l^2-1)
#   x := (t^2-1) / (2*(cot(pi/a)+t*cot(pi/b)))
#   y := sqrt(csc(pi/a)^2 - (x-cot(pi/a))^2)
#   V = [i, x+y*i, t*i, -x+y*i]   (z_a=i, z_c=x+y*i, z_b=t*i, z_c*=-x+y*i)
#
# Mapping to OUR (delta_0 order7, delta_1 order2, delta_inf order3) from ben1's L1
# (pilot1_L1_triangle.jl): delta_inf fixes i and P0 (order 7, delta_0) sits on the SAME
# axis (t*i), P1 (order 2, delta_1) sits off-axis (x+y*i). So in the engine's (a,b,c)
# naming: engine-a := our order-at-i := 3 (delta_inf), engine-b := our order-on-axis := 7 (delta_0),
# engine-c := our order-off-axis := 2 (delta_1).
using Nemo
prec = 200
CC = AcbField(prec); RR = ArbField(prec); piR = const_pi(RR)

function kmat(theta); c=cos(CC(theta/2)); s=sin(CC(theta/2)); return matrix(CC,2,2,[c,s,-s,c]); end
function scale_mat(y); sy=sqrt(CC(y)); return matrix(CC,2,2,[sy,CC(0),CC(0),1/sy]); end
function mobius_apply(M,z); a=M[1,1];b=M[1,2];c=M[2,1];d=M[2,2]; return (a*z+b)/(c*z+d); end

a_eng, b_eng, c_eng = 3, 7, 2   # engine-labelled orders for (z_a, z_b, z_c)
Aeng = piR/a_eng; Beng = piR/b_eng; Ceng = piR/c_eng
l = (cos(Aeng)*cos(Beng) + cos(Ceng)) / (sin(Aeng)*sin(Beng))
t = l + sqrt(l^2 - 1)
cotA = cos(Aeng)/sin(Aeng); cotB = cos(Beng)/sin(Beng); cscA = 1/sin(Aeng)
x = (t^2 - 1) / (2*(cotA + t*cotB))
y = sqrt(cscA^2 - (x - cotA)^2)
println("engine formula: l=",l,"  t=",t,"  x=",x,"  y=",y)

z_a = CC(0,1)
z_c = CC(x,y)
z_b = CC(0,1)*t
z_cstar = CC(-x,y)
V = [z_a, z_c, z_b, z_cstar]
println("kite V = ", V)

# --- cross-check against ben1's L1 construction (s0inf/s1inf via law of cosines, our own labels) ---
a_ord,b_ord,c_ord = 7,2,3
A0=piR/a_ord; A1=piR/b_ord; Ainf=piR/c_ord
cosh_s0inf = (cos(A0)*cos(Ainf)+cos(A1))/(sin(A0)*sin(Ainf))
cosh_s1inf = (cos(A1)*cos(Ainf)+cos(A0))/(sin(A1)*sin(Ainf))
s0inf = acosh(cosh_s0inf); s1inf = acosh(cosh_s1inf)
y0 = exp(s0inf); y1 = exp(s1inf)
println("\ncross-check: engine t (= our P0 height y0) : t=",t,"  y0=",y0,"  match(tol 1e-30)? ", abs(real(t)-real(y0))<RR(10)^(-30))

ang_sign,e0,e1,einf = 1,-1,1,-1
g0 = scale_mat(y0)
g1 = kmat(ang_sign*piR/c_ord) * scale_mat(y1)
P0 = mobius_apply(g0, CC(0,1))
P1 = mobius_apply(g1, CC(0,1))
println("cross-check: engine z_c (=our P1) : z_c=",z_c,"  P1=",P1,
        "  match(tol 1e-30)? ", abs(real(z_c)-real(P1))<RR(10)^(-30) && abs(imag(z_c)-imag(P1))<RR(10)^(-30))

delta_inf = kmat(einf*2*piR/c_ord)
delta_0   = g0 * kmat(e0*2*piR/a_ord) * inv(g0)
delta_1   = g1 * kmat(e1*2*piR/b_ord) * inv(g1)
println("sanity delta_inf*delta_1*delta_0 ~ I: ", delta_inf*delta_1*delta_0)

# export kite + generators for L4 use
open("scratchpad/pilot1_ben2_kite_export.txt","w") do io
    println(io, "V1=z_a=",z_a); println(io,"V2=z_c=",z_c); println(io,"V3=z_b=",z_b); println(io,"V4=z_c*=",z_cstar)
    println(io, "delta_0=",delta_0); println(io,"delta_1=",delta_1); println(io,"delta_inf=",delta_inf)
end
println("\nDONE")
