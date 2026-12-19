# PILOT-2 ben4 / step 0 -- SECOND CALIBRATION POINT: KMSV Example 5.26.
#   (5,5,5) triple  sigma_0 = sigma_1 = (1 2 3 4 5),  sigma_inf = (1 4 2 5 3),  G = Z/5Z,
#   genus 2, HYPERELLIPTIC, published solution  y^2 = x^6 - x/6  and  phi.
#
# ruling 1803 (ben4 dispatch) step 0.  Purpose (dispatch, verbatim):
#   (i)  dim S_2 = 2
#   (ii) the hyperelliptic discriminator answers correctly on a REAL hyperelliptic curve
#        (ben3's positive control was synthetic -- ben3 cert U-D4)
#   (iii) match against the published y^2 = x^6 - x/6 and phi   (ben3-grade pass/fail)
#
# ** ALL PREDICTIONS BELOW WERE WRITTEN BEFORE ANY (5,5,5) NUMBER WAS COMPUTED. **
# They are derived on paper in the ben4 report; the printed KMSV coefficients enter ONLY
# through the s-free ratios (parameter-free) listed in PRED[].
#
# U-D3 compliance (ben3 cert): the hyperelliptic fit is built from EVALUATION rows, never
# from high-index series coefficients.  Coefficient-level statements are confined to
# n <= 20, where ben2/ben3 measured coefficient stability directly.
#
#   usage:  julia pilot2_ben4_d_ex526.jl <N>
include(joinpath(@__DIR__, "pilot2_ben4_c_ex526_lib.jl"))

const NDEG = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 191
const OUTJ = joinpath(@__DIR__, "pilot2_ben4_d_ex526_N$(NDEG)_out.json")
println("=== PILOT-2 ben4 / step 0 : KMSV Example 5.26  (5,5,5) genus 2   N=", NDEG, " ===")

# =========================================================================================
# 0.  group layer  (independent of everything numerical)
# =========================================================================================
idp = collect(1:DEG)
rel_cba = cmpp(cmpp(sigma_c, sigma_b), sigma_a)      # left-to-right, spec sec.1.1
rel_abc = cmpp(cmpp(sigma_a, sigma_b), sigma_c)
grp = let S = Set{Vector{Int}}(); frontier=[idp]
    while !isempty(frontier)
        nf = Vector{Vector{Int}}()
        for p in frontier, q in (sigma_a, sigma_b, sigma_c)
            r = cmpp(p,q); r in S || (push!(S,r); push!(nf,r))
        end
        frontier = nf
    end
    S
end
cent = [p for p in grp if all(cmpp(p,q)==cmpp(q,p) for q in (sigma_a,sigma_b,sigma_c))]
ncyc(p) = (seen=falses(length(p)); c=0; for i in 1:length(p); if !seen[i]; c+=1; j=i; while !seen[j]; seen[j]=true; j=p[j]; end; end; end; c)
genus_rh = div(DEG*(0-2) + sum(DEG - ncyc(p) for p in (sigma_a,sigma_b,sigma_c)), 2) + 1
centS5 = let c = 0
    # full S_5 scan for the centraliser of G = <sigma_a>
    function perms(n); res=Vector{Vector{Int}}(); v=collect(1:n)
        function rec(k); if k>n; push!(res,copy(v)); else; for i in k:n; v[k],v[i]=v[i],v[k]; rec(k+1); v[k],v[i]=v[i],v[k]; end; end; end
        rec(1); res; end
    length([p for p in perms(DEG) if cmpp(p,sigma_a)==cmpp(sigma_a,p)])
end
@printf("[group] |G| = %d   relator sigma_c*sigma_b*sigma_a = id : %s   (other order %s)\n",
        length(grp), rel_cba==idp, rel_abc==idp)
@printf("[group] genus by Riemann-Hurwitz = %d   Aut(dessin) = |C_{S_%d}(G)| = %d  (GALOIS dessin)\n",
        genus_rh, DEG, centS5)
@assert length(grp)==5 && rel_cba==idp && genus_rh==2

# =========================================================================================
# 1.  hyperbolic layer sanity  (ben1 [G2']/[G3'] transplanted)
# =========================================================================================
pmI(M) = maximum(abs.(M-ID2)) < 1e-40 || maximum(abs.(M+ID2)) < 1e-40
rin_over_rho = Float64(RIN/RHO)
@printf("[hyp] rho (closed form sqrt(2cos(pi/5)-1)) = %.15f   FD inradius/rho = %.7f\n",
        Float64(RHO), rin_over_rho)
@printf("[hyp] delta_a^5 = +-I : %s   delta_c*delta_b*delta_a = +-I : %s\n",
        pmI(mpow(delta_a,DEG)), pmI(delta_c*delta_b*delta_a))
@printf("[hyp] N for D digits: N(20) = %d,  N(25) = %d,  N used = %d\n",
        ceil(Int, 20/(-log10(Float64(RHO))))-1, ceil(Int, 25/(-log10(Float64(RHO))))-1, NDEG)
# membership / idempotence spot check on the reduction (ben1 [G3'-a],[G3'-b])
let nb=0, nid=0, ntest=120
    for m in 0:ntest-1
        w = RHO*BF("0.93")*exp(CB(0,1)*2*PI_BF*(BF(m)+BF("0.137"))/ntest)
        zr,gam,gamp,nit,conv,np = gamma_reduce(zco(w))
        (gamp[1]==1 && conv) || (nb += 1)
        zr2,_,_,_,_,_ = gamma_reduce(zr)
        abs(wco(zr2)-wco(zr)) < 1e-40 || (nid += 1)
    end
    @printf("[hyp] reduction: membership failures %d / %d,  idempotence failures %d\n", nb, ntest, nid)
    @assert nb==0 && nid==0
end

# =========================================================================================
# 2.  L5' -- basis of S_2 (dim 2)
# =========================================================================================
t0 = time()
sb = solve_basis(fit_points(NDEG), 2, NDEG)
@printf("[L5] rows %d x cols %d   (D2 largest-gap) rank %d -> dim %d   gap %.4e runner-up %.4e   [%.1f s]\n",
        sb.rows, NDEG+1, sb.rank, sb.dim, Float64(sb.gap), Float64(sb.runner), time()-t0)
# --- ABSOLUTE-FLOOR rank (ruling 1803(a)): count pivot norms below 10^(-D/2) x leading ---
absfloor(pn, D) = (thr = pn[1]*BF(10)^(-D/2); count(x -> x < thr, pn))
hd = Float64[]; hs = Float64[]
for bi in 1:size(sb.E,1), w in hold_points()
    v = defect(Vector{CB}(sb.E[bi,:]), w, 2); v === nothing && continue
    push!(hd, Float64(v[1]/v[2]))
end
Datt = -log10(maximum(hd))
@printf("[L5] echelon pivots n = %s   held-out defect max %.4e (n=%d)  -> attained D = %.2f digits\n",
        string(sb.pivots), maximum(hd), length(hd), Datt)
nker_abs = absfloor(sb.pivnorms, Datt)
@printf("[L5] dim by ABSOLUTE FLOOR 10^(-D/2) = %d   (prediction 2)   dim by largest-gap = %d\n",
        nker_abs, sb.dim)
@assert sb.dim == 2 && sb.pivots == [0,1]

fhat = Vector{CB}(sb.E[1,:]); ghat = Vector{CB}(sb.E[2,:])

# --- lacunarity mod 5 (structural, no input): a_n = 0 unless n = 0 mod 5 ; g_n = 0 unless 1 mod 5
lacun(v, r) = begin
    on  = maximum(abs(v[n+1]) for n in 0:min(60,length(v)-1) if n % 5 == r)
    off = maximum(abs(v[n+1]) for n in 0:min(60,length(v)-1) if n % 5 != r)
    (Float64(on), Float64(off), Float64(off/on))
end
lf = lacun(fhat,0); lg = lacun(ghat,1)
@printf("[lac] f: on-class(0 mod 5) max %.4e  off-class max %.4e  ratio %.4e\n", lf...)
@printf("[lac] g: on-class(1 mod 5) max %.4e  off-class max %.4e  ratio %.4e\n", lg...)

# =========================================================================================
# 3.  truncated power-series algebra (M terms; only n <= 20 is ever read)
# =========================================================================================
const MS = 46
smul(a,b) = (c = zeros(CB, MS); for i in 1:MS, j in 1:MS-i+1; c[i+j-1] += a[i]*b[j]; end; c)
sinv(a)   = (c = zeros(CB, MS); c[1] = 1/a[1];
             for n in 2:MS; s = zero(CB); for j in 2:n; s += a[j]*c[n-j+1]; end; c[n] = -s/a[1]; end; c)
sdiv(a,b) = smul(a, sinv(b))
F = CB[fhat[n] for n in 1:MS]                 # f^(u) = sum_n F[n] u^(n-1)  = 1 + ...
G1 = CB[ghat[n+1] for n in 1:MS]              # g^(u)/u = sum_n G1[n] u^(n-1) = 1 + ...
# x^ = F/(u*G1) = u^{-1} * XS  with XS = F/G1   ==>  x^ = sum_n XS[n] u^(n-2)
XS = sdiv(F, G1)
# dx^/du = sum_n (n-2) XS[n] u^(n-3) = u^{-2} * sum_n DX[n] u^(n-1)
DX = zeros(CB, MS); for n in 1:MS; DX[n] = (n-2)*XS[n]; end
# y^ = (dx^/du)/g^ = u^{-2}*DX / (u*G1) = u^{-3} * (DX/G1)
YS = sdiv(DX, G1)                                                  # y^ = u^{-3} * sum YS[n] u^(n-1)
# phi^ = (y^ + x^3)/(2 x^3) ;  x^3 = u^{-3} * X3 with X3 = XS^3
X3 = smul(smul(XS,XS),XS)
NUM = YS .+ X3                                                     # u^{-3} * NUM
PHI = sdiv(NUM, 2 .* X3)                                           # dimensionless
lp = (maximum(abs(PHI[n+1]) for n in 0:40 if n%5==0 && n>0),
      maximum(abs(PHI[n+1]) for n in 0:40 if n%5!=0))
phi_lead0 = maximum(abs(PHI[n+1]) for n in 0:4)   # phi^ must vanish to order exactly 5
@printf("[phi] phi^ = (y+x^3)/(2x^3): max|coeff u^0..u^4| %.4e (pred 0) ; on-class(5|n,n>0) max %.4e ; off-class max %.4e ; ratio %.4e\n",
        Float64(phi_lead0), Float64(lp[1]), Float64(lp[2]), Float64(lp[2]/lp[1]))

# =========================================================================================
# 4.  PARAMETER-FREE (s-free) comparison with the PRINTED KMSV Example 5.26 values
#     printed:  f/(1-w)^2 = 1 + 120/5! v^5 + 21/10! v^10 - 45864/15! v^15 + 237414996/20! v^20
#               g/(1-w)^2 = v - 3/6! v^6 - 126/11! v^11 - 366912/16! v^16          (v = Theta w)
#               x = f/g   = v^-1 + 3/(10*4!) v^4 + 1218/(55*9!) v^9
#               y^2 = x^6 - x/6 ;   phi(w) = 1/24 v^5 - 1/1152 v^10 + 23/1824768 v^15
#     ours is the SAME echelon basis in u = w/rho, so a_n = f_n s^n, g^_n = g_n s^(n-1)
#     with s = Theta*rho UNKNOWN.  Every ratio below is s-free  ==>  ZERO fitted parameters.
# =========================================================================================
fac(n) = prod(BF[BF(i) for i in 1:n]; init=BF(1))
# ---- PRINTED-DATA-ONLY FORENSIC (no input from our computation) -------------------------
# The printed f-series shows the v^5 coefficient as 120/5! = 1.  But the printed x and g
# force it: x = f/g = v^-1 (1 + (f_5 - g_6) v^5 + ...), so  f_5 = x_4 + g_6.
#   x_4 = 3/(10*4!) = 1/80 ,  g_6 = -3/6! = -1/240   ==>  f_5 = 1/80 - 1/240 = 1/120 = 1/5!.
# The three printed objects are mutually inconsistent unless the displayed numerator 120 is 1.
# Every s-free invariant below is therefore computed with  f_5 = 1/5!.
const F5_DISPLAYED = BF(120)/fac(5)
const F5_FORCED    = BF(3)/(10*fac(4)) + (-BF(3)/fac(6))          # = x_4 + g_6
@printf("
[forensic] printed f_5 as displayed (120/5!) = %.15f ; FORCED by printed x and g = %.18f ; ratio = %.10f
",
        Float64(F5_DISPLAYED), Float64(F5_FORCED), Float64(F5_DISPLAYED/F5_FORCED))
@printf("[forensic] F5_FORCED * 5! = %.18f  (exactly 1 => the displayed numerator 120 should be 1)
",
        Float64(F5_FORCED*fac(5)))
const P5 = F5_FORCED
a5 = fhat[6]                                   # = f_5 * s^5  ==>  s^5 = a5/P5 = 120*a5
PRED = Any[
 ("a10 / a5^2",        fhat[11]/a5^2,            CB((BF(21)/fac(10))/P5^2)),
 ("a15 / a5^3",        fhat[16]/a5^3,            CB((-BF(45864)/fac(15))/P5^3)),
 ("a20 / a5^4",        fhat[21]/a5^4,            CB((BF(237414996)/fac(20))/P5^4)),
 ("g6  / a5",          ghat[7]/a5,               CB((-BF(3)/fac(6))/P5)),
 ("g11 / a5^2",        ghat[12]/a5^2,            CB((-BF(126)/fac(11))/P5^2)),
 ("g16 / a5^3",        ghat[17]/a5^3,            CB((-BF(366912)/fac(16))/P5^3)),
 ("x_4 / a5",          XS[6]/a5,                 CB((BF(3)/(10*fac(4)))/P5)),
 ("x_9 / a5^2",        XS[11]/a5^2,              CB((BF(1218)/(55*fac(9)))/P5^2)),
 ("phi_5  / a5",       PHI[6]/a5,                CB((BF(1)/24)/P5)),
 ("phi_10 / a5^2",     PHI[11]/a5^2,             CB((-BF(1)/1152)/P5^2)),
 ("phi_15 / a5^3",     PHI[16]/a5^3,             CB((BF(23)/1824768)/P5^3)),
]
println("\n[s-free]  parameter-free invariants (ours vs printed KMSV Ex 5.26)")
sfree_max = 0.0; sfree = Any[]
for (nm, ours, pr) in PRED
    rel = Float64(abs(ours-pr)/max(abs(pr), BF(1e-300)))
    global sfree_max = max(sfree_max, rel)
    push!(sfree, Dict("name"=>nm, "ours_re"=>string(real(ours)), "ours_im"=>string(imag(ours)),
                      "printed"=>string(real(pr)), "rel_residual"=>rel))
    @printf("   %-16s ours %+.20f %+.20fi   printed %+.20f   rel %.3e\n",
            nm, Float64(real(ours)), Float64(imag(ours)), Float64(real(pr)), rel)
end
@printf("[s-free] worst relative residual over %d parameter-free invariants = %.4e\n", length(PRED), sfree_max)
@printf("[s-free] s^5 = a5 = %+.20f %+.20fi   |s| = %.15f  (rho*|Theta|)\n",
        Float64(real(a5)), Float64(imag(a5)), Float64(abs(a5))^0.2)

# =========================================================================================
# 5.  the HYPERELLIPTIC DISCRIMINATOR on a REAL hyperelliptic curve  (ben3 U-D4 gap)
#     KMSV's own test, built from EVALUATION rows (U-D3).
#     columns:  y^2 | y, yx, yx^2, yx^3 | 1, x, ..., x^6      (12 columns, deg u <= 3, deg v <= 6)
#     prediction: kernel dim exactly 1; normalised so coeff(y^2)=1 the kernel is
#                 y^2 - x^6 - B x = 0  with B = -a5/6 and every other coefficient 0.
# =========================================================================================
const EV_R   = BF[BF("0.50"), BF("0.58"), BF("0.66")]      # fit radii, fractions of rho (frozen)
const EV_OFF = BF[BF("0.1379"), BF("0.2110"), BF("0.2872")]
const EV_Q   = 23
const HO_R   = BF("0.72"); const HO_OFF = BF("0.4571"); const HO_Q = 19   # held-out shell
evalser(c::Vector{CB}, u::CB) = (s=CB(0); for n in length(c):-1:1; s = s*u + c[n]; end; s)
function xy_at(u::CB)
    Fv = evalser(fhat, u); Gv = evalser(ghat, u)
    dF = evalser(CB[(n-1)*fhat[n] for n in 1:length(fhat)], u)/u   # sum n a_n u^(n-1)
    dG = evalser(CB[(n-1)*ghat[n] for n in 1:length(ghat)], u)/u
    x  = Fv/Gv
    dx = (dF*Gv - Fv*dG)/Gv^2
    (x, dx/Gv)
end
pts_fit = CB[]; for (si,rr) in enumerate(EV_R), m in 0:EV_Q-1
    push!(pts_fit, rr*exp(CB(0,1)*2*PI_BF*(BF(m)+EV_OFF[si])/EV_Q)); end
pts_ho  = CB[HO_R*exp(CB(0,1)*2*PI_BF*(BF(m)+HO_OFF)/HO_Q) for m in 0:HO_Q-1]
function hyp_matrix(pts)
    A = Matrix{CB}(undef, length(pts), 12)
    for (i,u) in enumerate(pts)
        x,y = xy_at(u)
        A[i,1] = y*y
        for j in 0:3; A[i,2+j] = y*x^j; end
        for j in 0:6; A[i,6+j] = x^j; end
        A[i,:] ./= sqrt(sum(abs2, A[i,:]))
    end
    A
end
Ah = hyp_matrix(pts_fit)
cs = BF[sqrt(sum(abs2, @view Ah[:,j])) for j in 1:12]          # column equilibration
Ahs = Ah ./ reshape(CB.(cs), 1, 12)
pivh, pnh, Rmh = rrqr_fast(Ahs)
kh_abs = absfloor(pnh, Datt); kh_gap = 12 - rank_from_largest_gap(pnh)[1]
@printf("\n[hyp-test] pivot norms /s1 : %s\n", join([@sprintf("%.2e", Float64(p/pnh[1])) for p in pnh], " "))
@printf("[hyp-test] kernel dim: ABSOLUTE FLOOR(10^-D/2 = %.1e) = %d   largest-gap = %d   (prediction 1)\n",
        10.0^(-Datt/2), kh_abs, kh_gap)
rank_h = 12 - max(kh_abs, 1)
Kh = kernel_basis(Ahs, pivh, Rmh, rank_h, 12)
vh = Vector{CB}(Kh[1,:]) ./ CB.(cs)                            # undo the equilibration
vh ./= vh[1]                                                   # normalise coeff(y^2) = 1
Bmeas = -vh[7]                                                 # y^2 = ... ; column 7 is x^1
labels = ["y^2","y","y*x","y*x^2","y*x^3","1","x","x^2","x^3","x^4","x^5","x^6"]
println("[hyp-test] kernel vector (coeff(y^2) normalised to 1), i.e. y^2 + u(x)y - v(x) = 0:")
for j in 1:12
    @printf("   %-6s %+.18e %+.18ei   |.| %.3e\n", labels[j], Float64(real(vh[j])), Float64(imag(vh[j])), Float64(abs(vh[j])))
end
pred_B = -(a5/P5)/6          # B = -s^5/6 ,  s^5 = a5/f_5 = 120 a5
@printf("[hyp-test] PREDICTION x^6 coeff = -1 : measured %+.15f%+.15fi   (residual %.3e)\n",
        Float64(real(vh[12])), Float64(imag(vh[12])), Float64(abs(vh[12]+1)))
@printf("[hyp-test] PREDICTION B = -s^5/6 = -20*a5 : measured B = %+.18e%+.18ei  predicted %+.18e%+.18ei  rel %.4e\n",
        Float64(real(Bmeas)), Float64(imag(Bmeas)), Float64(real(pred_B)), Float64(imag(pred_B)),
        Float64(abs(Bmeas-pred_B)/abs(pred_B)))
zero_idx = [2,3,4,5,6,8,9,10,11]     # u(x) coefficients and x^0,x^2..x^5 : all predicted 0
@printf("[hyp-test] largest |coefficient| among the %d monomials predicted ABSENT = %.4e (relative to 1)\n",
        length(zero_idx), Float64(maximum(abs(vh[j]) for j in zero_idx)))
# held-out residual of the fitted relation
ho_res = 0.0
for u in pts_ho
    x,y = xy_at(u); r = y*y + (vh[2]+vh[3]*x+vh[4]*x^2+vh[5]*x^3)*y + sum(vh[6+j]*x^j for j in 0:6)
    sc = max(abs(y*y), abs(x)^6)
    global ho_res = max(ho_res, Float64(abs(r)/sc))
end
@printf("[hyp-test] HELD-OUT (radius %.2f rho, %d pts, disjoint from the fit shells) max relative residual = %.4e\n",
        Float64(HO_R), length(pts_ho), ho_res)

# =========================================================================================
# 6.  Sym^2 kernel in genus 2  (reported; NOT a hyperellipticity discriminator here)
# =========================================================================================
Asym = Matrix{CB}(undef, length(pts_fit), 3)
for (i,u) in enumerate(pts_fit)
    Fv = evalser(fhat,u); Gv = evalser(ghat,u)
    Asym[i,:] = CB[Fv*Fv, Fv*Gv, Gv*Gv]; Asym[i,:] ./= sqrt(sum(abs2, Asym[i,:]))
end
cs2 = BF[sqrt(sum(abs2, @view Asym[:,j])) for j in 1:3]
_,pn2,_ = rrqr_fast(Asym ./ reshape(CB.(cs2),1,3))
@printf("\n[sym2 g=2] pivot norms /s1 : %s  -> kernel dim by absolute floor = %d  (h^0(2K)=3 = #monomials, so 0 for EVERY genus-2 curve; NOT a discriminator)\n",
        join([@sprintf("%.3e", Float64(p/pn2[1])) for p in pn2]," "), absfloor(pn2, Datt))

res = Dict("schema"=>"pilot2-ben4-ex526/v1","N"=>NDEG,"rho"=>string(RHO),"prec_bits"=>precision(BF),
  "group"=>Dict("order"=>length(grp),"relator_cba"=>rel_cba==idp,"relator_abc"=>rel_abc==idp,
                "genus_RH"=>genus_rh,"C_S5_of_G"=>centS5,"galois_dessin"=>centS5==DEG),
  "hyperbolic"=>Dict("rho"=>Float64(RHO),"inradius_over_rho"=>rin_over_rho,
                "delta_a_pow5_is_pm_I"=>pmI(mpow(delta_a,DEG)),"relator_dcdbda"=>pmI(delta_c*delta_b*delta_a)),
  "L5"=>Dict("rows"=>sb.rows,"dim_largest_gap"=>sb.dim,"dim_predicted"=>2,"pivots"=>sb.pivots,
             "gap_ratio"=>Float64(sb.gap),"runner_up"=>Float64(sb.runner),
             "kernel_dim_absolute_floor"=>nker_abs,
             "heldout_defect_max"=>maximum(hd),"heldout_n"=>length(hd),"attained_D"=>Datt),
  "lacunarity"=>Dict("f_on"=>lf[1],"f_off"=>lf[2],"f_ratio"=>lf[3],
                     "g_on"=>lg[1],"g_off"=>lg[2],"g_ratio"=>lg[3],
                     "phi_leading_u0_u4_max"=>Float64(phi_lead0),"phi_on"=>Float64(lp[1]),"phi_off"=>Float64(lp[2]),
                     "phi_ratio"=>Float64(lp[2]/lp[1])),
  "printed_forensic"=>Dict(
     "displayed_f5"=>Float64(F5_DISPLAYED),
     "f5_forced_by_printed_x_and_g"=>Float64(F5_FORCED),
     "forced_times_5factorial"=>Float64(F5_FORCED*fac(5)),
     "ratio_displayed_over_forced"=>Float64(F5_DISPLAYED/F5_FORCED),
     "statement"=>"KMSV p.49 prints f/(1-w)^2 = 1 + (120/5!)(Theta w)^5 + ... ; p.50 prints x = f/g = (Theta w)^-1 + (3/(10*4!))(Theta w)^4 + ... and g/(1-w)^2 = (Theta w) - (3/6!)(Theta w)^6 - ... .  x = f/g forces f_5 = x_4 + g_6 = 1/80 - 1/240 = 1/120 = 1/5!, i.e. the displayed numerator 120 must be 1.  This is a printed-data-only inconsistency, established with no input from our computation.",
     "phi_formula"=>"KMSV p.50 prints phi(x,y) = (y+1)/(2x^3).  On y^2 = x^6 - x/6 this function has degree 6 (a pole of order 6 at the Weierstrass point (0,0)) and so is not the degree-5 Belyi map.  (y+x^3)/(2x^3) has degree 5, divisor 5*inf_- - 5*(0,0), and its w-expansion begins (1/24)(Theta w)^5 -- exactly the printed phi(w).  The displayed 1 should be x^3."),
  "s_free_invariants"=>sfree, "s_free_worst_rel"=>sfree_max, "n_s_free"=>length(PRED),
  "a5_re"=>string(real(a5)),"a5_im"=>string(imag(a5)),
  "hyperelliptic_test"=>Dict(
     "columns"=>labels, "n_fit_points"=>length(pts_fit), "fit_radii_over_rho"=>Float64.(EV_R),
     "kernel_dim_absolute_floor"=>kh_abs, "kernel_dim_largest_gap"=>kh_gap, "kernel_dim_predicted"=>1,
     "pivnorms_over_s1"=>[Float64(p/pnh[1]) for p in pnh],
     "kernel_re"=>[string(real(v)) for v in vh], "kernel_im"=>[string(imag(v)) for v in vh],
     "x6_coeff_residual"=>Float64(abs(vh[12]+1)),
     "B_measured_re"=>string(real(Bmeas)),"B_measured_im"=>string(imag(Bmeas)),
     "B_predicted_minus_s5_over_6_rel"=>Float64(abs(Bmeas-pred_B)/abs(pred_B)),
     "largest_absent_coefficient"=>Float64(maximum(abs(vh[j]) for j in zero_idx)),
     "heldout_radius_over_rho"=>Float64(HO_R),"heldout_npts"=>length(pts_ho),
     "heldout_max_relative_residual"=>ho_res),
  "sym2_genus2"=>Dict("pivnorms_over_s1"=>[Float64(p/pn2[1]) for p in pn2],
     "kernel_dim_absolute_floor"=>absfloor(pn2,Datt),
     "note"=>"h^0(2K)=3g-3=3 equals the number of degree-2 monomials, so the Sym^2 kernel is 0 for EVERY genus-2 curve; this is NOT a hyperellipticity discriminator in genus 2"))
open(OUTJ,"w") do io; JSON3.pretty(io, res); end
println("\nEXPORTED= ", OUTJ)
