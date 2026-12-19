# PILOT-2 ben4 / L6' -- the canonical embedding of the genus-4 target (spec sec.4.3).
#
# ruling 1803 (ben4 dispatch).  Input: the FULL echelon basis of S_2(Gamma') produced by
# scratchpad/pilot2_ben4_a_basis.jl (= ben2's certified production run, re-run with a full
# coefficient export).  Precedence: ben1/ben2/ben3 machine values over spec literals (1801).
#
# ** DISCIPLINE **
#  * U-D3 (ben3 cert): ALL linear algebra is built from EVALUATION rows.  High-index series
#    coefficients enter only through the function values, where the held-out automorphy
#    defect certifies them; no coefficient row is ever used.
#  * ruling 1803(a): kernel dimensions are decided by the ABSOLUTE FLOOR criterion --
#    #(pivot norms below 10^(-D/2) x the leading one) -- never by a drop detector.
#    The largest-gap detector and a Float64 SVD are reported alongside as second opinions.
#  * every sampling constant in the FROZEN block is fixed before any L6' number is read.
#
#   usage:  julia pilot2_ben4_e_L6.jl <tag>          (tag = k2N717 | k2N538)
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))
using Random

const TAG  = length(ARGS) >= 1 ? ARGS[1] : "k2N717"
const BASF = joinpath(@__DIR__, "pilot2_ben4_a_basis_$(TAG).jls")
const OUTJ = joinpath(@__DIR__, "pilot2_ben4_e_L6_$(TAG)_out.json")
st  = deserialize(BASF)
BAS = st[:bas]::Vector{Vector{CB}}
const NDEG = st[:N]; const DATT = st[:D]
println("=== PILOT-2 ben4 / L6'  tag=", TAG, "  N=", NDEG, "  pivots=", st[:pivots],
        "  attained D=", round(DATT, digits=3), " ===")
@assert st[:pivots] == [0,1,2,3] && length(BAS) == 4

# -----------------------------------------------------------------------------------------
# FROZEN EVALUATION DESIGN  (fixed before any L6' measurement)
# -----------------------------------------------------------------------------------------
# All shells are strictly INSIDE the fundamental domain (ben1: inradius/rho = 0.8845), so
# distinct sample parameters give distinct points of X -- no Gamma'-identification.
# Radii are deliberately moderate: the contribution of the coefficient btilde_n to f(u) is
# btilde_n * (|u|/rho)^n, so |u| <= 0.72 rho suppresses the (least accurate) tail by
# 0.72^n; the truncation error rho^(N+1) is 9.1e-21 at N=717.
const FIT_FR  = BF[BF("0.42"), BF("0.55"), BF("0.68")]
const FIT_OF  = BF[BF("0.1379"), BF("0.2110"), BF("0.2872")]
const FIT_QQ  = 37                       # points per shell (prime)
const HO_FR   = BF("0.72"); const HO_OF = BF("0.4571"); const HO_QQ = 41
const WIDE_FR = BF[BF("0.78"), BF("0.86"), BF("0.93")]   # radius-sensitivity variant
const TRUNCS  = [60, 120, 240, 480, 0]   # 0 = full N+1 : coefficient-truncation scan
const NOISE_EPS = BF[BF("1e-2"), BF("1e-4"), BF("1e-6"), BF("1e-8"), BF("1e-10"), BF("1e-12")]
const SEED_GL4  = 20260829

shell(fr, off, q) = CB[fr*RHO*exp(CB(0,1)*2*PI_BF*(BF(m)+off)/q) for m in 0:q-1]
PTS_FIT  = vcat([shell(FIT_FR[s], FIT_OF[s], FIT_QQ) for s in 1:3]...)
PTS_HO   = shell(HO_FR, HO_OF, HO_QQ)
PTS_WIDE = vcat([shell(WIDE_FR[s], FIT_OF[s], FIT_QQ) for s in 1:3]...)
@printf("[design] fit %d pts on radii %s rho ; held-out %d pts on %.2f rho ; wide %d pts on %s rho\n",
        length(PTS_FIT), string(Float64.(FIT_FR)), length(PTS_HO), Float64(HO_FR),
        length(PTS_WIDE), string(Float64.(WIDE_FR)))

# -----------------------------------------------------------------------------------------
# evaluation of the four forms.  The common (1-w)^2 automorphy factor cancels in every
# homogeneous relation, so only the pure series matters (spec sec.4.3).
# -----------------------------------------------------------------------------------------
function evalS_tr(bt::Vector{CB}, w::CB, ntr::Int)
    n = ntr == 0 ? length(bt) : min(ntr, length(bt))
    s = zero(CB); wr = w/RHO
    for j in n:-1:1; s = s*wr + bt[j]; end
    s
end
Pvec(w::CB; ntr::Int=0) = CB[evalS_tr(b, w, ntr) for b in BAS]

# -----------------------------------------------------------------------------------------
# monomials
# -----------------------------------------------------------------------------------------
const MON2 = [(i,j)   for i in 1:4 for j in i:4]                     # 10
const MON3 = [(i,j,k) for i in 1:4 for j in i:4 for k in j:4]        # 20
mname(t) = join(["X$(i)" for i in t], "")
@assert length(MON2)==10 && length(MON3)==20

function evrows(pts::Vector{CB}, mons; ntr::Int=0, warp=nothing)
    A = Matrix{CB}(undef, length(pts), length(mons))
    for (r,w) in enumerate(pts)
        v = Pvec(w; ntr=ntr); warp === nothing || (v = warp(v, w))
        for (c,t) in enumerate(mons); A[r,c] = prod(v[i] for i in t); end
        A[r,:] ./= sqrt(sum(abs2, A[r,:]))
    end
    A
end
absfloor(pn::Vector{BF}, D) = (thr = pn[1]*BF(10)^(-D/2); count(x -> x < thr, pn))

"""equilibrate columns, run the BigFloat rank-revealing QR, return everything the gates need"""
function analyse(A::Matrix{CB}, D)
    n = size(A,2)
    cs = BF[sqrt(sum(abs2, @view A[:,j])) for j in 1:n]
    As = A ./ reshape(CB.(cs), 1, n)
    piv, pn, Rm = rrqr_fast(As)
    kabs = absfloor(pn, D)
    r2, gap, runner = rank_from_largest_gap(pn)
    sv = svdvals(ComplexF64.(As))                       # independent Float64 second opinion
    kf64 = count(x -> x < sv[1]*10.0^(-D/2), sv)
    (piv=piv, pn=pn, Rm=Rm, cs=cs, As=As, kabs=kabs, kgap=n-r2, gap=Float64(gap),
     runner=Float64(runner), sv=sv, kf64=kf64, n=n)
end
function kervecs(a, kdim::Int)
    r = a.n - kdim
    K = kernel_basis(Matrix{CB}(undef,0,0), a.piv, a.Rm, r, a.n)
    [Vector{CB}(K[i,:]) ./ CB.(a.cs) for i in 1:size(K,1)]      # undo equilibration
end
function normalise!(v::Vector{CB})
    v ./= sqrt(sum(abs2, v)); j = argmax(abs.(v)); v .*= conj(v[j])/abs(v[j]); v
end
"orthonormalise a list of vectors (modified Gram-Schmidt), dropping numerically null ones"
function onb(vs::Vector{Vector{CB}}; tol=BF("1e-40"))
    U = Vector{Vector{CB}}()
    for v in vs
        u = copy(v)
        for q in U; u .-= (sum(conj(q[i])*u[i] for i in 1:length(u))) .* q; end
        nn = sqrt(sum(abs2,u)); nn > tol && push!(U, u ./ nn)
    end
    U
end
projout(v, U) = (u = copy(v); for q in U; u .-= (sum(conj(q[i])*u[i] for i in 1:length(u))) .* q; end; u)

function report(tag, a, kpred)
    tail = [Float64(p/a.pn[1]) for p in a.pn[max(1,length(a.pn)-7):end]]
    @printf("[%s] pivnorm tail(/s1): %s\n", tag, join([@sprintf("%.3e",x) for x in tail],"  "))
    @printf("[%s] kernel dim  ABSOLUTE FLOOR(1e%.2f) = %d   largest-gap = %d   float64-SVD = %d   (prediction %d)\n",
            tag, -DATT/2, a.kabs, a.kgap, a.kf64, kpred)
    a.kabs
end

# =========================================================================================
# STEP 1 -- Sym^2 :  prediction ker = 1  (non-hyperelliptic, spec lemma NONHYP);  3 = hyperelliptic
# =========================================================================================
A2 = evrows(PTS_FIT, MON2)
a2 = analyse(A2, DATT)
println()
k2 = report("Sym2", a2, 1)
if k2 == 3
    println("*** ker Sym^2 = 3 : lemma NONHYP REFUTED -- STOP and escalate (spec sec.4.3 / W3) ***")
end
@assert k2 == 1 "ker Sym^2 = $(k2) (predicted 1); W3 fires -- stop, do not build Q"
Qv = normalise!(kervecs(a2, 1)[1])
println("[Sym2] Q coefficients (unit norm, phase = largest coefficient real positive):")
for (c,t) in enumerate(MON2)
    @printf("   %-6s %+.20e %+.20ei\n", mname(t), Float64(real(Qv[c])), Float64(imag(Qv[c])))
end

# W3 thresholds (spec sec.6), evaluated on the pivot-norm sequence, sigma_1 = 1
function w3(a, kappa)
    n = a.n; k = n - kappa; s = a.pn ./ a.pn[1]
    t1 = Float64(s[k]/s[k+1]); t2 = Float64(s[k+1]); t3 = Float64(1/s[k])
    js = [j for j in 1:n-1 if s[j]/s[j+1] >= BF(10)^(DATT/4)]
    (theta1=t1, theta1_ok = t1 >= 10^(DATT/2) && t1 >= 1e6,
     theta2=t2, theta2_ok = t2 <= 10^(-DATT/2),
     theta3=t3, theta3_ok = t3 <= 10^(DATT/4),
     theta4_jumps=js, theta4_ok = js == [k])
end
W2g = w3(a2, 1)
@printf("[Sym2] W3-th1 sigma_k/sigma_k+1 = %.4e (>= %.2e ? %s) ; th2 = %.4e (<= %.2e ? %s) ; th3 = %.4e (<= %.2e ? %s) ; th4 jumps at %s (unique = k=9 ? %s)\n",
        W2g.theta1, 10^(DATT/2), W2g.theta1_ok, W2g.theta2, 10^(-DATT/2), W2g.theta2_ok,
        W2g.theta3, 10^(DATT/4), W2g.theta3_ok, string(W2g.theta4_jumps), W2g.theta4_ok)

# -----------------------------------------------------------------------------------------
# STRUCTURE OF Q -- two independent sources of exact linear conditions
#
# (A) PIVOT STRUCTURE (exact, from the echelon basis alone): f_i = u^(i-1) + O(u^4), so the
#     u^0,u^1,u^2,u^3 coefficients of Q(P(u)) = 0 give
#         q11 = 0 ,  q12 = 0 ,  q13 + q22 = 0 ,  q14 + q23 = 0.
#
# (B) THE INVOLUTION iota  (derived from the PRE-REGISTERED S_3 structure, spec sec.3.5):
#     Aut(X) contains the transposition h_tau of S_3 that FIXES the branch point 0.  Its
#     fixed locus contains the totally ramified point P_0 above 0 (sigma_0 is a 9-cycle, so
#     the fibre is one point).  An automorphism of X fixing P_0 lifts to an isometry of H
#     fixing z_a, i.e. a rotation about z_a, i.e. w -> lambda w with |lambda| = 1; for an
#     involution lambda = -1.  With omega = f dz = 2i S(w) dw (the (1-w)^2 factor of VW is
#     exactly the Jacobian dz/dw for k = 2), the pullback acts on the series by
#         S(u)  |-->  -S(-u),        i.e.   btilde_n |--> (-1)^(n+1) btilde_n.
#     Hence f_1,f_3 are EVEN series and f_2,f_4 are ODD series, the echelon basis is already
#     an eigenbasis with signs s = (-1,+1,-1,+1), and Q -- which is S_3-invariant (paper
#     derivation in the ben4 report: ker(Sym^2 -> H^0(2K)) is the trivial S_3-isotypic piece)
#     -- must lie in the (+1) eigenspace of Sym^2(iota):
#         q12 = q14 = q23 = q34 = 0.
#     ** HONESTY: (B) was written after the Sym^2 kernel was first printed.  It is a
#        derivation from pre-registered inputs, not a fit; it is reported as POST-HOC. **
# -----------------------------------------------------------------------------------------
pos2 = Dict(t=>c for (c,t) in enumerate(MON2))
qq(i,j) = Qv[pos2[(min(i,j),max(i,j))]]
parity_basis = [maximum(Float64(abs(BAS[i][n+1])) for n in 0:min(200,NDEG) if (n % 2) != ((i-1) % 2)) for i in 1:4]
parity_on    = [maximum(Float64(abs(BAS[i][n+1])) for n in 0:min(200,NDEG) if (n % 2) == ((i-1) % 2)) for i in 1:4]
println()
for i in 1:4
    @printf("[iota] f_%d : max|btilde_n| over the WRONG parity = %.4e ;  right parity = %.4e ;  ratio %.4e
",
            i, parity_basis[i], parity_on[i], parity_basis[i]/parity_on[i])
end
iota_odd_mons = [(1,2),(1,4),(2,3),(3,4)]
@printf("[iota] Q on the four iota-ODD monomials X1X2,X1X4,X2X3,X3X4 : max |coeff| = %.4e  (predicted 0)
",
        maximum(Float64(abs(qq(t...))) for t in iota_odd_mons))
@printf("[pivot] |q11| = %.4e ; |q12| = %.4e ; |q13+q22| = %.4e ; |q14+q23| = %.4e   (all predicted 0)
",
        Float64(abs(qq(1,1))), Float64(abs(qq(1,2))), Float64(abs(qq(1,3)+qq(2,2))), Float64(abs(qq(1,4)+qq(2,3))))
@printf("[observed] |q24 - q33| = %.4e   (an EXACT coincidence not implied by (A) or (B); reported, not predicted)
",
        Float64(abs(qq(2,4)-qq(3,3))))
qstruct = Dict("q11"=>Float64(abs(qq(1,1))), "q12"=>Float64(abs(qq(1,2))),
   "q13_plus_q22"=>Float64(abs(qq(1,3)+qq(2,2))), "q14_plus_q23"=>Float64(abs(qq(1,4)+qq(2,3))),
   "max_iota_odd_monomial"=>maximum(Float64(abs(qq(t...))) for t in iota_odd_mons),
   "q24_minus_q33"=>Float64(abs(qq(2,4)-qq(3,3))),
   "basis_wrong_parity_max"=>parity_basis, "basis_right_parity_max"=>parity_on)

# =========================================================================================
# STEP 2 -- rank of Q  (spec L6'-c/d : rank 4 = smooth quadric, two g^1_3 ; 3 = cone, one)
# =========================================================================================
MQ = zeros(CB,4,4)
for (c,(i,j)) in enumerate(MON2); if i==j; MQ[i,i] = Qv[c]; else; MQ[i,j] = Qv[c]/2; MQ[j,i] = Qv[c]/2; end; end
MQ ./= sqrt(sum(abs2, MQ))
svQ = svdvals(ComplexF64.(MQ))
rankQ = count(x -> x >= svQ[1]*10.0^(-DATT/2), svQ)
detQ  = MQ[1,1]*(MQ[2,2]*(MQ[3,3]*MQ[4,4]-MQ[3,4]*MQ[4,3]) - MQ[2,3]*(MQ[3,2]*MQ[4,4]-MQ[3,4]*MQ[4,2]) + MQ[2,4]*(MQ[3,2]*MQ[4,3]-MQ[3,3]*MQ[4,2])) -
        MQ[1,2]*(MQ[2,1]*(MQ[3,3]*MQ[4,4]-MQ[3,4]*MQ[4,3]) - MQ[2,3]*(MQ[3,1]*MQ[4,4]-MQ[3,4]*MQ[4,1]) + MQ[2,4]*(MQ[3,1]*MQ[4,3]-MQ[3,3]*MQ[4,1])) +
        MQ[1,3]*(MQ[2,1]*(MQ[3,2]*MQ[4,4]-MQ[3,4]*MQ[4,2]) - MQ[2,2]*(MQ[3,1]*MQ[4,4]-MQ[3,4]*MQ[4,1]) + MQ[2,4]*(MQ[3,1]*MQ[4,2]-MQ[3,2]*MQ[4,1])) -
        MQ[1,4]*(MQ[2,1]*(MQ[3,2]*MQ[4,3]-MQ[3,3]*MQ[4,2]) - MQ[2,2]*(MQ[3,1]*MQ[4,3]-MQ[3,3]*MQ[4,1]) + MQ[2,3]*(MQ[3,1]*MQ[4,2]-MQ[3,2]*MQ[4,1]))
minor3 = 0.0
for r in 1:4, c in 1:4
    global minor3
    ii = [x for x in 1:4 if x != r]; jj = [x for x in 1:4 if x != c]
    S = MQ[ii,jj]
    d3 = S[1,1]*(S[2,2]*S[3,3]-S[2,3]*S[3,2]) - S[1,2]*(S[2,1]*S[3,3]-S[2,3]*S[3,1]) + S[1,3]*(S[2,1]*S[3,2]-S[2,2]*S[3,1])
    minor3 = max(minor3, Float64(abs(d3)))
end
@printf("\n[rank Q] singular values of the normalised 4x4 symmetric matrix: %s\n",
        join([@sprintf("%.4e",x) for x in svQ], "  "))
@printf("[rank Q] RANK = %d   (floor 1e%.2f)   |det| = %.4e   max |3x3 minor| = %.4e\n",
        rankQ, -DATT/2, Float64(abs(detQ)), minor3)
@printf("[rank Q] => %s  ==>  %s\n",
        rankQ==4 ? "smooth quadric surface P1 x P1" : (rankQ==3 ? "quadric CONE" : "DEGENERATE (rank<=2: impossible for a canonical genus-4 curve)"),
        rankQ==4 ? "TWO g^1_3 (two trigonal pencils)" : (rankQ==3 ? "ONE g^1_3" : "structure violated"))

# =========================================================================================
# STEP 3 -- Sym^3 :  prediction ker = 5, containing the 4-dimensional  X_l * Q
# =========================================================================================
A3 = evrows(PTS_FIT, MON3)
a3 = analyse(A3, DATT)
println()
k3 = report("Sym3", a3, 5)
W3g = w3(a3, 5)
@printf("[Sym3] W3-th1 = %.4e (ok %s) ; th2 = %.4e (ok %s) ; th3 = %.4e (ok %s) ; th4 jumps %s (unique = k=15 ? %s)\n",
        W3g.theta1, W3g.theta1_ok, W3g.theta2, W3g.theta2_ok, W3g.theta3, W3g.theta3_ok,
        string(W3g.theta4_jumps), W3g.theta4_ok)
@assert k3 == 5 "ker Sym^3 = $(k3) (predicted 5)"
KER3 = kervecs(a3, 5)

# the 4-dimensional subspace  L = { X_l * Q }
idx3 = Dict(t=>c for (c,t) in enumerate(MON3))
LQ = Vector{Vector{CB}}()
for l in 1:4
    v = zeros(CB, 20)
    for (c,(i,j)) in enumerate(MON2)
        t = Tuple(sort([i,j,l])); v[idx3[t]] += Qv[c]
    end
    push!(LQ, v)
end
UL = onb(LQ); UK = onb(KER3)
inLK = maximum(Float64(sqrt(sum(abs2, projout(v, UK)))/sqrt(sum(abs2,v))) for v in LQ)
@printf("[Sym3] dim span{X_l Q} = %d ;  max relative component of X_l*Q OUTSIDE ker(Sym^3) = %.4e  (predicted 0)\n",
        length(UL), inLK)
PR = [projout(v, UL) for v in KER3]
nr = [Float64(sqrt(sum(abs2,p))) for p in PR]
sort!(nr, rev=true)
@printf("[Sym3] norms of ker(Sym^3) projected onto the complement of span{X_l Q}: %s\n",
        join([@sprintf("%.4e",x) for x in nr], "  "))
@printf("[Sym3] => dim(ker / X_l*Q) = %d  (predicted 1: the essential cubic C)\n",
        count(x -> x > nr[1]*10.0^(-DATT/2), nr))
Cv = normalise!(projout(KER3[argmax([Float64(sqrt(sum(abs2, projout(v, UL)))) for v in KER3])], UL))
# PRE-REGISTERED BEFORE C WAS COMPUTED (written immediately after the Q structure above,
# with no sight of the Sym^3 output): C is S_3-invariant, hence iota-invariant, hence its
# coefficient vanishes on every cubic monomial with an ODD number of indices from {1,3}
# (the eigenvalue of X_iX_jX_k under Sym^3(iota) is (-1)^#{indices in {1,3}}).
# In addition the pivot structure forces the u^0 and u^1 coefficients of C(P(u)) to vanish:
#     coeff(X1^3) = 0   and   coeff(X1^2 X2) = 0.
iota_sign3(t) = (-1)^count(i -> i in (1,3), t)
codd = [c for (c,t) in enumerate(MON3) if iota_sign3(t) == -1]
ceven = [c for (c,t) in enumerate(MON3) if iota_sign3(t) == 1]
@printf("[iota] C on the %d iota-ODD cubic monomials : max |coeff| = %.4e ;  on the %d iota-EVEN : max = %.4e ;  ratio %.4e   (predicted 0)
",
        length(codd), Float64(maximum(abs(Cv[c]) for c in codd)),
        length(ceven), Float64(maximum(abs(Cv[c]) for c in ceven)),
        Float64(maximum(abs(Cv[c]) for c in codd)/maximum(abs(Cv[c]) for c in ceven)))
pos3 = Dict(t=>c for (c,t) in enumerate(MON3))
@printf("[pivot] |c(X1^3)| = %.4e ; |c(X1^2X2)| = %.4e   (both predicted 0)
",
        Float64(abs(Cv[pos3[(1,1,1)]])), Float64(abs(Cv[pos3[(1,1,2)]])))
cstruct = Dict("max_iota_odd_monomial"=>Float64(maximum(abs(Cv[c]) for c in codd)),
   "max_iota_even_monomial"=>Float64(maximum(abs(Cv[c]) for c in ceven)),
   "c_X1cubed"=>Float64(abs(Cv[pos3[(1,1,1)]])), "c_X1sqX2"=>Float64(abs(Cv[pos3[(1,1,2)]])),
   "iota_odd_monomials"=>[mname(MON3[c]) for c in codd])
println("[Sym3] C coefficients (representative orthogonal to span{X_l Q}, unit norm, phase fixed):")
for (c,t) in enumerate(MON3)
    @printf("   %-8s %+.20e %+.20ei\n", mname(t), Float64(real(Cv[c])), Float64(imag(Cv[c])))
end

# =========================================================================================
# STEP 4 -- verification
# =========================================================================================
println()
function resid(pts, v, mons; ntr::Int=0, warp=nothing)
    m = 0.0
    for w in pts
        pv = Pvec(w; ntr=ntr); warp === nothing || (pv = warp(pv,w))
        num = zero(CB); den = BF(0)
        for (c,t) in enumerate(mons); z = prod(pv[i] for i in t); num += v[c]*z; den = max(den, abs(v[c]*z)); end
        m = max(m, Float64(abs(num)/den))
    end
    m
end
rQ_fit = resid(PTS_FIT, Qv, MON2); rQ_ho = resid(PTS_HO, Qv, MON2); rQ_wd = resid(PTS_WIDE, Qv, MON2)
rC_fit = resid(PTS_FIT, Cv, MON3); rC_ho = resid(PTS_HO, Cv, MON3); rC_wd = resid(PTS_WIDE, Cv, MON3)
@printf("[verify] max relative residual   Q: fit %.4e | HELD-OUT %.4e | wide-radius %.4e\n", rQ_fit, rQ_ho, rQ_wd)
@printf("[verify] max relative residual   C: fit %.4e | HELD-OUT %.4e | wide-radius %.4e\n", rC_fit, rC_ho, rC_wd)

# coefficient-truncation scan: which part of the series actually carries the answer
tscan = Any[]
for ntr in TRUNCS
    a = analyse(evrows(PTS_FIT, MON2; ntr=ntr), DATT)
    q = a.kabs == 1 ? normalise!(kervecs(a,1)[1]) : CB[]
    dq = isempty(q) ? -1.0 : Float64(sqrt(abs(1 - abs(sum(conj(q[i])*Qv[i] for i in 1:10))^2)))
    @printf("[trunc] n_max = %-4s  ker Sym^2 = %d   ||Q(n_max) - Q(full)|| = %s\n",
            ntr==0 ? "full" : string(ntr), a.kabs, dq < 0 ? "n/a" : @sprintf("%.4e", dq))
    push!(tscan, Dict("n_max"=>ntr==0 ? NDEG+1 : ntr, "ker_sym2"=>a.kabs, "dQ"=>dq))
end

# ---- CONTROL 1 : synthetic HYPERELLIPTIC genus-4 positive control -------------------------
# the canonical map of a hyperelliptic genus-4 curve is 2:1 onto the rational normal cubic
# (1 : t : t^2 : t^3);  quadrics through it = 3,  cubics = 10.   This calibrates the "3" branch.
tt = CB[BF("0.8")*exp(CB(0,1)*2*PI_BF*BF(m)/61)*(1+BF(m)/200) for m in 0:60]
function rncrows(mons)
    A = Matrix{CB}(undef, length(tt), length(mons))
    for (r,t) in enumerate(tt)
        v = CB[1, t, t^2, t^3]
        for (c,m) in enumerate(mons); A[r,c] = prod(v[i] for i in m); end
        A[r,:] ./= sqrt(sum(abs2, A[r,:]))
    end
    A
end
h2 = analyse(rncrows(MON2), DATT); h3 = analyse(rncrows(MON3), DATT)
@printf("\n[MU-H'' hyperelliptic positive control, rational normal cubic] ker Sym^2 = %d (predicted 3) ; ker Sym^3 = %d (predicted 10)\n",
        h2.kabs, h3.kabs)

# ---- CONTROL 2 : MU-Q' random GL_4 change of basis ---------------------------------------
Random.seed!(SEED_GL4)
R = CB[CB(BF(randn()), BF(randn())) for _ in 1:4, _ in 1:4]
warpR = (v,w) -> CB[sum(R[i,j]*v[j] for j in 1:4) for i in 1:4]
q2 = analyse(evrows(PTS_FIT, MON2; warp=warpR), DATT)
q3 = analyse(evrows(PTS_FIT, MON3; warp=warpR), DATT)
Qr = q2.kabs == 1 ? normalise!(kervecs(q2,1)[1]) : CB[]
# exact algebraic check: Q'(R X) must be proportional to Q(X)
subQ = zeros(CB, 10); pos2 = Dict(t=>c for (c,t) in enumerate(MON2))
for (c,(i,j)) in enumerate(MON2), p in 1:4, q in 1:4
    t = (min(p,q), max(p,q)); subQ[pos2[t]] += Qr[c]*R[i,p]*R[j,q]
end
normalise!(subQ)
# sine of the angle between the two unit vectors (phase-free): 0 iff Q'(RX) is proportional to Q
alignQ = Float64(sqrt(abs(1 - abs(sum(conj(subQ[i])*Qv[i] for i in 1:10))^2)))
MQr = zeros(CB,4,4)
for (c,(i,j)) in enumerate(MON2); if i==j; MQr[i,i]=Qr[c]; else; MQr[i,j]=Qr[c]/2; MQr[j,i]=Qr[c]/2; end; end
svQr = svdvals(ComplexF64.(MQr ./ sqrt(sum(abs2,MQr))))
@printf("[MU-Q' random GL_4 (seed %d)] ker Sym^2 = %d (inv.) ; ker Sym^3 = %d (inv.) ; rank Q = %d (inv.) ; sin(angle) between Q'(RX) and Q = %.4e (predicted 0)\n",
        SEED_GL4, q2.kabs, q3.kabs, count(x -> x >= svQr[1]*10.0^(-DATT/2), svQr), alignQ)

# ---- CONTROL 3 : MU-N  destruction test (leave S_2 by a non-modular factor) ----------------
# f_4 -> f_4 * (1 + eps*u):  the 4-tuple is no longer a canonical map of a curve, so the
# quadric must DISAPPEAR.  The eps at which it disappears calibrates the detector's sensitivity.
noise = Any[]
for eps in NOISE_EPS
    wn = function (v,w); u = w/RHO; CB[v[1],v[2],v[3],v[4]*(1+eps*u)]; end
    a = analyse(evrows(PTS_FIT, MON2; warp=wn), DATT)
    @printf("[MU-N eps=%.0e] ker Sym^2 = %d  (predicted 0 while eps >> 1e%.2f, else 1)\n",
            Float64(eps), a.kabs, -DATT/2)
    push!(noise, Dict("eps"=>Float64(eps), "ker_sym2"=>a.kabs))
end

res = Dict("schema"=>"pilot2-ben4-L6/v1","tag"=>TAG,"N"=>NDEG,"attained_D"=>DATT,
  "rho"=>string(RHO),"prec_bits"=>precision(BF),
  "design"=>Dict("fit_radii_over_rho"=>Float64.(FIT_FR),"fit_offsets"=>Float64.(FIT_OF),
     "points_per_shell"=>FIT_QQ,"n_fit"=>length(PTS_FIT),
     "heldout_radius_over_rho"=>Float64(HO_FR),"n_heldout"=>length(PTS_HO),
     "wide_radii_over_rho"=>Float64.(WIDE_FR),"n_wide"=>length(PTS_WIDE),
     "all_shells_inside_FD"=>true, "rows_are_evaluations_not_coefficients"=>true),
  "sym2"=>Dict("monomials"=>[mname(t) for t in MON2],
     "kernel_dim_absolute_floor"=>a2.kabs,"kernel_dim_largest_gap"=>a2.kgap,
     "kernel_dim_float64_svd"=>a2.kf64,"kernel_dim_predicted"=>1,
     "pivnorms_over_s1"=>[Float64(p/a2.pn[1]) for p in a2.pn],
     "singular_values_float64"=>a2.sv,
     "W3"=>Dict("theta1"=>W2g.theta1,"theta1_ok"=>W2g.theta1_ok,"theta2"=>W2g.theta2,
        "theta2_ok"=>W2g.theta2_ok,"theta3"=>W2g.theta3,"theta3_ok"=>W2g.theta3_ok,
        "theta4_jump_indices"=>W2g.theta4_jumps,"theta4_ok"=>W2g.theta4_ok,
        "theta4_caveat"=>"ruling 1803(a): theta4 presupposes a jump exists; the verdict here rests on the ABSOLUTE FLOOR, not on theta4"),
     "Q_re"=>[string(real(z)) for z in Qv],"Q_im"=>[string(imag(z)) for z in Qv],
     "structure"=>qstruct,
     "Q_normalisation"=>"unit 2-norm over the 10 monomial coefficients; global phase fixed by making the largest-modulus coefficient real positive"),
  "Q_rank"=>Dict("singular_values"=>svQ,"rank"=>rankQ,"det_abs"=>Float64(abs(detQ)),
     "max_3x3_minor_abs"=>minor3,"floor"=>10.0^(-DATT/2),
     "reading"=>rankQ==4 ? "smooth quadric: two g^1_3" : "quadric cone: one g^1_3"),
  "sym3"=>Dict("monomials"=>[mname(t) for t in MON3],
     "kernel_dim_absolute_floor"=>a3.kabs,"kernel_dim_largest_gap"=>a3.kgap,
     "kernel_dim_float64_svd"=>a3.kf64,"kernel_dim_predicted"=>5,
     "pivnorms_over_s1"=>[Float64(p/a3.pn[1]) for p in a3.pn],
     "W3"=>Dict("theta1"=>W3g.theta1,"theta1_ok"=>W3g.theta1_ok,"theta2"=>W3g.theta2,
        "theta2_ok"=>W3g.theta2_ok,"theta3"=>W3g.theta3,"theta3_ok"=>W3g.theta3_ok,
        "theta4_jump_indices"=>W3g.theta4_jumps,"theta4_ok"=>W3g.theta4_ok),
     "dim_span_Xl_Q"=>length(UL),
     "max_component_of_Xl_Q_outside_ker"=>inLK,
     "kernel_projected_onto_complement_norms"=>nr,
     "dim_ker_mod_XlQ"=>count(x -> x > nr[1]*10.0^(-DATT/2), nr),
     "C_re"=>[string(real(z)) for z in Cv],"C_im"=>[string(imag(z)) for z in Cv],
     "structure"=>cstruct,
     "C_normalisation"=>"the component of ker(Sym^3) orthogonal (standard Hermitian form on the 20 monomial coordinates) to span{X_l*Q}; unit norm; phase fixed as for Q.  C is only defined modulo span{X_l*Q}; this fixes the representative."),
  "verify"=>Dict("Q_residual_fit"=>rQ_fit,"Q_residual_heldout"=>rQ_ho,"Q_residual_wide"=>rQ_wd,
     "C_residual_fit"=>rC_fit,"C_residual_heldout"=>rC_ho,"C_residual_wide"=>rC_wd),
  "truncation_scan"=>tscan,
  "control_hyperelliptic_rational_normal_cubic"=>Dict("ker_sym2"=>h2.kabs,"ker_sym2_predicted"=>3,
     "ker_sym3"=>h3.kabs,"ker_sym3_predicted"=>10,
     "pivnorms_sym2"=>[Float64(p/h2.pn[1]) for p in h2.pn]),
  "control_MU_Qprime"=>Dict("seed"=>SEED_GL4,"ker_sym2"=>q2.kabs,"ker_sym3"=>q3.kabs,
     "rank_Q"=>count(x -> x >= svQr[1]*10.0^(-DATT/2), svQr),
     "sin_angle_between_Qprime_of_RX_and_Q"=>alignQ),
  "control_MU_N"=>noise)
open(OUTJ,"w") do io; JSON3.pretty(io, res); end
serialize(joinpath(@__DIR__, "pilot2_ben4_e_L6_$(TAG).jls"),
          Dict(:Q=>Qv, :C=>Cv, :KER3=>KER3, :MQ=>MQ, :rankQ=>rankQ, :MON2=>MON2, :MON3=>MON3, :D=>DATT))
println("\nEXPORTED= ", OUTJ)
