# PILOT-2 ben4 / step 4(iii) -- S_3 equivariance of the standard model, numerically.
#
# ruling 1803 (ben4 dispatch) step 2/4(iii).  Paper derivation (ben4 report, recorded in the
# cert BEFORE this script was written):
#
#   H^0(K) = triv + sgn + std  as an S_3-representation   (from dim V^{C_3} = g(X/C_3) = 2,
#       dim V^{S_3} = g(X/S_3) = 1, dim V^{tau} = g(X/C_2) = 2 -- spec sec.3.5)
#   Sym^2 V = 3 triv + 1 sgn + 3 std      H^0(2K) = 2 triv + 1 sgn + 3 std
#       ==> ker(Sym^2 -> H^0(2K)) = triv   ==>  Q is S_3-INVARIANT      [dim 1 -- predicted]
#   Sym^3 V = 4 triv + 4 sgn + 6 std      H^0(3K) = 2 triv + 3 sgn + 5 std
#       ==> ker(Sym^3 -> H^0(3K)) = 2 triv + sgn + std   [dim 5 -- predicted]
#       V*Q = triv + sgn + std            [dim 4 -- predicted]
#       ==> ker / V*Q = triv              ==>  C is S_3-INVARIANT       [dim 1 -- predicted]
#   (The isotypic bookkeeping predicts the observed kernel dimensions 1, 5, 4 exactly.)
#
# The involution:  the transposition of S_3 fixing the branch point 0 fixes P_0 (sigma_0 is a
# 9-cycle, so the fibre over 0 is a single point), hence lifts to a rotation of H about z_a,
# hence acts on the disc coordinate by w -> -w and on the series by S(u) -> -S(-u).
# In the echelon basis this is  iota = diag(-1,+1,-1,+1)  -- confirmed to 1e-73 in step L6'.
#
# THE ORDER-3 ELEMENT.  A has eigenvalues (1,1,omega,omega^2) (Chevalley-Weil, spec sec.3.5).
# Write E_1, E_om, E_om2 for its eigenspaces.  iota swaps E_om and E_om2 and acts on E_1 with
# eigenvalues (+1,-1), so E_1 = <v_+> + <v_-> with v_+ in <f_2,f_4>, v_- in <f_1,f_3>.
# Because A*Q = Q and the e_3^2, e_4^2, e_i e_3, e_i e_4 monomials have A-weight != 1,
#   E_om, E_om2 are Q-ISOTROPIC and E_1 = {E_om + E_om2}^(perp Q).
# Conversely, given ANY pair of lines <v_-> in <f_1,f_3>, <v_+> in <f_2,f_4>, the two
# Q-isotropic lines inside <v_-,v_+>^(perp Q) define an A with A*Q = Q AUTOMATICALLY.
# ==> the whole S_3 test collapses to TWO complex parameters and one residual:
#         does  C o A  equal  C  modulo V*Q ?
# 16 complex equations, 2 complex unknowns: a genuinely overdetermined test.
#
#   usage:  julia pilot2_ben4_f_S3.jl <tag>
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))
using Random
const TAG = length(ARGS) >= 1 ? ARGS[1] : "k2N717"
const OUTJ = joinpath(@__DIR__, "pilot2_ben4_f_S3_$(TAG)_out.json")
d = deserialize(joinpath(@__DIR__, "pilot2_ben4_e_L6_$(TAG).jls"))
MON2 = d[:MON2]; MON3 = d[:MON3]; DATT = d[:D]
Qb = d[:Q]::Vector{CB}; Cb = d[:C]::Vector{CB}
println("=== PILOT-2 ben4 / S_3 equivariance  tag=", TAG, "  rank Q = ", d[:rankQ], " ===")

const Z  = ComplexF64
Qc = Z.(Qb); Cc = Z.(Cb)
pos2 = Dict(t=>c for (c,t) in enumerate(MON2)); pos3 = Dict(t=>c for (c,t) in enumerate(MON3))
MQ = zeros(Z,4,4)
for (c,(i,j)) in enumerate(MON2); if i==j; MQ[i,i]=Qc[c]; else; MQ[i,j]=Qc[c]/2; MQ[j,i]=Qc[c]/2; end; end

"substitute X_i -> sum_j A_ij X_j into a cubic given by its 20 monomial coefficients"
function subst3(C::Vector{Z}, A::Matrix{Z})
    out = zeros(Z, 20)
    for (c,t) in enumerate(MON3)
        C[c] == 0 && continue
        for p in 1:4, q in 1:4, r in 1:4
            out[pos3[Tuple(sort([p,q,r]))]] += C[c]*A[t[1],p]*A[t[2],q]*A[t[3],r]
        end
    end
    out
end
function subst2(Q::Vector{Z}, A::Matrix{Z})
    out = zeros(Z, 10)
    for (c,t) in enumerate(MON2), p in 1:4, q in 1:4
        out[pos2[(min(p,q),max(p,q))]] += Q[c]*A[t[1],p]*A[t[2],q]
    end
    out
end
# V*Q  (4-dimensional) and the orthogonal projector onto its complement
LQ = [ (v = zeros(Z,20); for (c,(i,j)) in enumerate(MON2); v[pos3[Tuple(sort([i,j,l]))]] += Qc[c]; end; v) for l in 1:4]
UL = Vector{Vector{Z}}()
for v in LQ
    u = copy(v); for q in UL; u .-= dot(q,u).*q; end
    n = norm(u); n > 1e-12 && push!(UL, u./n)
end
projL(v) = (u = copy(v); for q in UL; u .-= dot(q,u).*q; end; u)
Cproj = projL(Cc); Cproj ./= norm(Cproj)
@printf("[setup] dim V*Q = %d ; |C - proj(C)| = %.3e\n", length(UL), norm(Cc./norm(Cc) - Cproj))

const OM = Z(cospi(2/3), sinpi(2/3))
"""A from the two lines <v_-> = <(1,0,al,0)>, <v_+> = <(0,1,0,be)> ; returns (A, ok)"""
function makeA(al::Z, be::Z)
    vm = Z[1,0,al,0]; vp = Z[0,1,0,be]
    Nn = Matrix{Z}(undef,2,4); Nn[1,:] = transpose(MQ*vm); Nn[2,:] = transpose(MQ*vp)
    W = nullspace(Nn)                                  # basis of {vm,vp}^(perp Q)
    size(W,2) == 2 || return (zeros(Z,4,4), false)
    G = transpose(W)*MQ*W                              # Q restricted to W (2x2 symmetric)
    a,b,c = G[1,1], G[1,2], G[2,2]                     # a s^2 + 2b s t + c t^2 = 0
    disc = b*b - a*c
    (abs(a) < 1e-13 && abs(b) < 1e-13) && return (zeros(Z,4,4), false)
    sq = sqrt(disc)
    e3 = abs(a) > 1e-13 ? W*Z[(-b+sq), a] : W*Z[c, -2b]
    e4 = Z[-e3[1], e3[2], -e3[3], e3[4]]               # iota(e3)
    B = hcat(vm, vp, e3, e4)
    abs(det(B)) < 1e-10 && return (zeros(Z,4,4), false)
    (B*diagm([Z(1),Z(1),OM,OM^2])*inv(B), true)
end
"residual = sine of the angle between proj(C o A) and proj(C)"
function resid(al::Z, be::Z)
    A, ok = makeA(al, be); ok || return 1.0
    v = projL(subst3(Cc, A)); nv = norm(v)
    nv < 1e-14 && return 1.0
    sqrt(max(0.0, 1 - abs(dot(Cproj, v./nv))^2))
end

# ---- multi-start Gauss-Newton on the 16-dimensional complex residual --------------------
function fvec(al::Z, be::Z)
    A, ok = makeA(al,be); ok || return fill(Z(1e3), 20)
    v = projL(subst3(Cc,A)); nv = norm(v); nv < 1e-14 && return fill(Z(1e3),20)
    v ./= nv; mu = dot(Cproj, v); v .- mu.*Cproj
end
function newton(al0::Z, be0::Z; iters=60)
    al, be = al0, be0
    for _ in 1:iters
        f = fvec(al,be); r = norm(f); r < 1e-13 && break
        h = 1e-6
        J = hcat((fvec(al+h,be) .- f)./h, (fvec(al,be+h) .- f)./h)
        s = try; -(J\f); catch; return (al,be,1.0); end
        (any(isnan,s) || norm(s) > 1e4) && return (al,be,1.0)
        step = 1.0; improved = false
        for _ in 1:25
            a2, b2 = al+step*s[1], be+step*s[2]
            if norm(fvec(a2,b2)) < r; al,be = a2,b2; improved = true; break; end
            step /= 2
        end
        improved || break
    end
    (al, be, norm(fvec(al,be)))
end
Random.seed!(1803)
best = (Z(0),Z(0),1e9); sols = Vector{Tuple{Z,Z,Float64}}()
for k in 1:600
    al0 = Z(3*randn(), 3*randn()); be0 = Z(3*randn(), 3*randn())
    al,be,r = newton(al0,be0)
    global best
    if r < 1e-10
        isnew = all(abs(al-s[1])+abs(be-s[2]) > 1e-6 for s in sols)
        isnew && push!(sols, (al,be,r))
    end
    r < best[3] && (best = (al,be,r))
end
@printf("\n[search] 600 random starts -> %d distinct solutions with residual < 1e-10 ; best residual overall %.4e\n",
        length(sols), best[3])
out = Dict("schema"=>"pilot2-ben4-S3/v1","tag"=>TAG,"rankQ"=>d[:rankQ],
           "n_starts"=>600,"n_solutions"=>length(sols),"best_residual"=>best[3])

if !isempty(sols)
    al,be,r = sols[1]
    A,_ = makeA(al,be)
    A ./= (det(A))^(1/4)
    ev = sort(eigvals(A), by = z -> angle(z))
    A3 = A*A*A
    QA = subst2(Qc, A); QA ./= norm(QA)
    sinQ = sqrt(max(0.0, 1 - abs(dot(Qc./norm(Qc), QA))^2))
    CA = projL(subst3(Cc,A)); mu = dot(Cproj, CA./norm(CA))
    IO = Z[-1 0 0 0; 0 1 0 0; 0 0 -1 0; 0 0 0 1]
    comm = norm(IO*A*IO - inv(A))/norm(A)
    @printf("[solution 1] alpha = %+.15f%+.15fi   beta = %+.15f%+.15fi   residual %.4e\n",
            real(al), imag(al), real(be), imag(be), r)
    @printf("[solution 1] eigenvalues of A (normalised det = 1): %s\n",
            join([@sprintf("%+.12f%+.12fi", real(z), imag(z)) for z in ev], "  "))
    @printf("[solution 1] |A^3 - scalar*I| / |A| = %.4e ;  trace(A)/(4th root of det) = %+.12f%+.12fi  (predicted 1)\n",
            norm(A3 - (tr(A3)/4)*I)/norm(A), real(tr(A)), imag(tr(A)))
    @printf("[solution 1] sin(angle) between Q o A and Q = %.4e (predicted 0, and AUTOMATIC by construction)\n", sinQ)
    @printf("[solution 1] C o A = mu * C  mod V*Q  with mu = %+.12f%+.12fi   (|mu| = %.12f)\n", real(mu), imag(mu), abs(mu))
    @printf("[solution 1] || iota A iota - A^(-1) || / ||A|| = %.4e   (predicted 0: iota inverts A, so <A,iota> = S_3)\n", comm)
    # eigenvalue multiplicities: how many eigenvalues equal each cube root of unity
    mult = [count(z -> abs(z - w) < 1e-6, ev ./ ev[argmax(abs.(ev))] ) for w in (Z(1),OM,OM^2)]
    @printf("[solution 1] eigenvalue multiplicities of A (normalised so that one eigenvalue is 1): %s  (Chevalley-Weil prediction (2,1,1))\n", string(mult))
    # the S_3-eigenbasis shape of Q:  alpha e1^2 + gamma e2^2 + delta e3 e4 , beta = 0
    vm = Z[1,0,al,0]; vp = Z[0,1,0,be]
    Nn = Matrix{Z}(undef,2,4); Nn[1,:] = transpose(MQ*vm); Nn[2,:] = transpose(MQ*vp)
    W = nullspace(Nn); G = transpose(W)*MQ*W
    a2,b2,c2 = G[1,1],G[1,2],G[2,2]; sq = sqrt(b2*b2-a2*c2)
    e3 = W*Z[(-b2+sq), a2]; e4 = Z[-e3[1],e3[2],-e3[3],e3[4]]
    Bm = hcat(vp, vm, e3, e4)                       # (e1,e2,e3,e4) = (triv, sgn, std, std)
    QE = zeros(Z,4,4); QE = transpose(Bm)*MQ*Bm     # Q in the S_3-eigenbasis
    QE ./= maximum(abs.(QE))
    println("[solution 1] Q in the S_3 eigenbasis (e1=triv, e2=sgn, e3/e4=std ; prediction: only (1,1),(2,2),(3,4),(4,3) nonzero):")
    for i in 1:4; println("      ", join([@sprintf("%+.3e%+.3ei", real(QE[i,j]), imag(QE[i,j])) for j in 1:4], "  ")); end
    offpred = maximum(abs(QE[i,j]) for i in 1:4, j in 1:4 if !((i,j) in ((1,1),(2,2),(3,4),(4,3))))
    @printf("[solution 1] largest entry OUTSIDE the predicted support = %.4e ; alpha=|Q_11| %.4e ; gamma=|Q_22| %.4e ; delta=|Q_34| %.4e\n",
            offpred, abs(QE[1,1]), abs(QE[2,2]), abs(QE[3,4]))
    CE = subst3(Cc, Bm)                              # C in the eigenbasis (substitute X = Bm Y)
    CE ./= maximum(abs.(CE))
    allow = Set([(1,1,1),(1,2,2),(1,3,4),(3,3,3),(4,4,4)])
    println("[solution 1] C in the S_3 eigenbasis (prediction: only X1^3, X1X2^2, X1X3X4, X3^3, X4^3 with c(X3^3)=c(X4^3)):")
    for (c,t) in enumerate(MON3)
        abs(CE[c]) > 1e-9 && @printf("      %-8s %+.12f%+.12fi %s\n", join(["X$i" for i in t]), real(CE[c]), imag(CE[c]),
                                     t in allow ? "" : "  <-- OUTSIDE the predicted support")
    end
    offC = maximum(abs(CE[c]) for (c,t) in enumerate(MON3) if !(t in allow))
    # C is defined only MODULO V*Q.  In the eigenbasis V*Q = span{e_l * Q_E}; reduce first.
    QE2 = zeros(Z,10)
    for (c,(i,j)) in enumerate(MON2); QE2[c] = (i==j) ? QE[i,i] : 2*QE[i,j]; end
    LQE = [ (v = zeros(Z,20); for (c,(i,j)) in enumerate(MON2); v[pos3[Tuple(sort([i,j,l]))]] += QE2[c]; end; v) for l in 1:4]
    bad = [c for (c,t) in enumerate(MON3) if !(t in allow)]
    lam = hcat([v[bad] for v in LQE]...) \ CE[bad]
    CEred = CE .- sum(lam[l].*LQE[l] for l in 1:4)
    offCr = maximum(abs(CEred[c]) for c in bad); scaleC = maximum(abs.(CEred))
    e33 = CEred[pos3[(3,3,3)]]; e44 = CEred[pos3[(4,4,4)]]
    @printf("[solution 1] BEFORE reducing mod V*Q, largest coefficient outside the invariant support = %.4e\n", offC)
    @printf("[solution 1] reduction coefficients |lambda_l| : %s\n", join([@sprintf("%.4e", abs(x)) for x in lam], "  "))
    println("[solution 1] AFTER reducing mod V*Q, C in the S_3 eigenbasis:")
    for (c,t) in enumerate(MON3)
        abs(CEred[c]) > 1e-12*scaleC && @printf("      %-8s %+.15f%+.15fi %s\n", join(["X$i" for i in t]),
            real(CEred[c]), imag(CEred[c]), t in allow ? "" : "  <-- OUTSIDE the predicted support")
    end
    @printf("[solution 1] largest coefficient OUTSIDE the predicted 4-dim invariant space, relative = %.4e  (predicted 0)\n", offCr/scaleC)
    @printf("[solution 1] |c(X3^3) - c(X4^3)| / |c(X3^3)| = %.4e  (predicted 0: the invariant is e3^3 + e4^3)\n",
            abs(e33-e44)/abs(e33))
    out["solution"] = Dict("alpha_re"=>real(al),"alpha_im"=>imag(al),"beta_re"=>real(be),"beta_im"=>imag(be),
      "residual"=>r, "eigenvalues_re"=>real.(ev), "eigenvalues_im"=>imag.(ev),
      "A_cubed_is_scalar_rel"=>norm(A3 - (tr(A3)/4)*I)/norm(A),
      "sin_angle_QoA_Q"=>sinQ, "mu_re"=>real(mu),"mu_im"=>imag(mu),"abs_mu"=>abs(mu),
      "iota_inverts_A_rel"=>comm, "eigenvalue_multiplicities"=>mult,
      "Q_eigenbasis_off_support_max"=>offpred,
      "Q_eigenbasis_alpha"=>abs(QE[1,1]),"Q_eigenbasis_gamma"=>abs(QE[2,2]),"Q_eigenbasis_delta"=>abs(QE[3,4]),
      "C_eigenbasis_off_support_max_before_reduction"=>offC,
      "C_eigenbasis_off_support_max_after_reduction_rel"=>offCr/scaleC,
      "C_reduction_lambdas_abs"=>[abs(x) for x in lam],
      "C_X3cubed_minus_X4cubed_rel"=>abs(e33-e44)/abs(e33), "C_X3cubed_abs"=>abs(e33),
      "C_eigenbasis_reduced_re"=>real.(CEred),"C_eigenbasis_reduced_im"=>imag.(CEred),
      "Q_eigenbasis_re"=>[real(QE[i,j]) for i in 1:4, j in 1:4],
      "Q_eigenbasis_im"=>[imag(QE[i,j]) for i in 1:4, j in 1:4],
      "A_re"=>[real(A[i,j]) for i in 1:4, j in 1:4], "A_im"=>[imag(A[i,j]) for i in 1:4, j in 1:4])
    out["all_solutions"] = [Dict("alpha_re"=>real(s[1]),"alpha_im"=>imag(s[1]),
                                "beta_re"=>real(s[2]),"beta_im"=>imag(s[2]),"residual"=>s[3]) for s in sols]
else
    println("[search] NO order-3 element found.  Reported as a NEGATIVE result; see the cert for scope.")
end
open(OUTJ,"w") do io; JSON3.pretty(io, out); end
println("\nEXPORTED= ", OUTJ)
