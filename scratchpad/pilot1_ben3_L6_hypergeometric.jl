# PILOT-1 ben3 -- L6 Delta-hauptmodul via KMSV Sec.4 explicit hypergeometric construction
# (papers/kmsv-1311.2081-numerical-belyi-maps.pdf, pp.33-36, eq 4.9-4.16, READ THIS BEN --
# corrects spec pilot_port_scheme_v1.md sec3.3's un-sourced reconstruction: KMSV expands
# AT the elliptic point p=z_a, NOT a generic point, and gives phi (Delta's own hauptmodul,
# X(Delta)=P^1) via 2F1 hypergeometric functions + Puiseux series reversion -- a fully
# EXPLICIT closed form requiring no linear-algebra fitting for the Delta side at all.
#
# Our labeling (frozen since ben1/ben2): a=3 (our delta_inf, fixes z_a=i),
# b=7 (our delta_0, on-axis z_b=t_ben2*i), c=2 (our delta_1, off-axis z_c).
using Nemo
prec = 150
CC = AcbField(prec); RR = ArbField(prec); piR = const_pi(RR)

a_ord, b_ord, c_ord = 3, 7, 2   # KMSV's (a,b,c) role assignment matching our z_a,z_b,z_c labeling

A = RR(1)/2 * (1 + RR(1)/a_ord - RR(1)/b_ord - RR(1)/c_ord)
B = RR(1)/2 * (1 + RR(1)/a_ord + RR(1)/b_ord - RR(1)/c_ord)
C = 1 + RR(1)/a_ord
println("A=",A,"  B=",B,"  C=",C)
println("check C-A-B = 1/c ? ", C-A-B, "  vs 1/c_ord=",RR(1)/c_ord)

# mu = z_b/i (real), from ben2's engine-formula t value (a_eng,b_eng,c_eng)=(3,7,2)
Aeng=piR/a_ord; Beng=piR/b_ord; Ceng=piR/c_ord
l = (cos(Aeng)*cos(Beng)+cos(Ceng))/(sin(Aeng)*sin(Beng))
mu = l + sqrt(l^2-1)
println("mu (=z_b/i, matches ben2's engine t) = ", mu)

# Pochhammer + hypergeometric series F(A,B,C;t), truncated to NT terms
function pochhammer(x, n)
    r = RR(1)
    for k in 0:n-1
        r *= (x+k)
    end
    return r
end
function fact_rr(n)
    r = RR(1)
    for k in 1:n
        r *= k
    end
    return r
end
function hyp2F1_coeffs(A,B,C,NT)
    return [pochhammer(A,n)*pochhammer(B,n)/(pochhammer(C,n)*fact_rr(n)) for n in 0:NT-1]
end

NT = 12
F1coeffs = hyp2F1_coeffs(A,B,C,NT)                              # F1(t)=F(A,B,C;t)
F2coeffs = hyp2F1_coeffs(1+A-C, 1+B-C, 2-C, NT)                  # F2(t)=t^{1-C} F(1+A-C,1+B-C,2-C;t), 1-C=-1/a_ord

println("F1 coeffs (first 6): ", F1coeffs[1:6])
println("F2's inner-F coeffs (first 6): ", F2coeffs[1:6])

# gamma-function ratio for kappa (4.13)
function gam(x); return gamma(CC(x)); end
kappa = ((mu-1)/(mu+1)) * real(gam(2-C)*gam(C-A)*gam(C-B) / (gam(1-A)*gam(1-B)*gam(C)))
println("kappa (4.13) = ", kappa)

println("\n=== sanity: F(A,B,C;1) via (4.12) since C-A-B=1/c_ord>0 ===")
F_at_1 = real(gam(C)*gam(C-A-B)/(gam(C-A)*gam(C-B)))
println("F(A,B,C;1) = ", F_at_1)

println("\nDONE (L6 Delta-side hypergeometric parameters + kappa computed and sanity-checked;")
println("full series reversion phi(w) [eq 4.16] and the Gamma-side S_8(Gamma) echelon basis")
println("[needed for L5's x=f1/f2, referenced to an external algorithm KMSV cites as [28,sec4.4],")
println("not reproduced in this paper] were NOT completed this ben -- see cert for the honest stop point.")
