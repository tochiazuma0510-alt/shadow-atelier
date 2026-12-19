# PILOT-2 ben3 / CAL -- [CAL-e] MU-H' (the hyperelliptic discriminator must not misfire)
# and the divisor gate for phi on OUR model (the analogue of the exact step-A3 test).
#   usage: julia pilot2_ben3_h_extra.jl <prod_tag>
include(joinpath(@__DIR__, "pilot2_ben3_d_lib.jl"))

const PTAG = length(ARGS) >= 1 ? ARGS[1] : "k2N418"
O = Dict{String,Any}()
put(k,v) = (O[k] = v; println(rpad(k,54), " ", v))

pj = JSON3.read(read(joinpath(@__DIR__,"pilot2_ben3_e_prod_$(PTAG)_out.json"), String))
gj = JSON3.read(read(joinpath(@__DIR__,"pilot2_ben3_f_geom_$(PTAG)_out.json"), String))
const NDEG = pj.N
E = [CB(parse(BF, String(pj.basis_re[i][j])), parse(BF, String(pj.basis_im[i][j])))
     for i in 1:3, j in 1:(NDEG+1)]
Fs = E[1,:]; Gs = E[2,:]; Hs = E[3,:]
evalpt(w) = [evalS(Fs,w), evalS(Gs,w), evalS(Hs,w)]

# ** DETECTOR NOTE (found while running MU-H', reported and not hidden) **
# rank_from_largest_gap is a rank-DROP detector: it returns argmax of the pivot-norm
# ratio sequence and therefore ALWAYS reports a drop, even for a full-rank matrix where
# there is none.  It is the right detector for [CAL-a]/F1/F3, where a kernel is known to
# exist and only its position is in question.  It is the WRONG detector for MU-H', whose
# whole content is "is the kernel EMPTY?".  For that question the criterion has to be
# absolute: the kernel is empty iff no pivot norm falls to the noise floor, i.e. iff
# sigma_min / sigma_max stays far above 10^(-D/2).  Both are reported below.
function kernel_dim(A, floor_exp::Float64)
    for n in 1:size(A,1)
        nr = sqrt(sum(abs2, @view A[n,:])); nr > 0 && (A[n,:] ./= nr)
    end
    piv, pn, Rm = rrqr_fast(A)
    r_drop, g, ru = rank_from_largest_gap(pn)
    lr = [Float64(log10(x/pn[1])) for x in pn]            # log10 of sigma_j / sigma_1
    kabs = count(<(floor_exp), lr)                        # pivots below the noise floor
    r_abs = size(A,2) - kabs
    (kabs, r_abs, r_drop, Float64(g), Float64(ru),
     [round(Float64(log10(x)),digits=2) for x in pn], lr,
     kabs == 1 ? kernel_basis(A, piv, Rm, r_abs, size(A,2)) : zeros(CB,0,0))
end
const FLOOR_EXP = -pj.attained_D/2

println("="^78); println("[CAL-e] MU-H'  hyperelliptic discriminator"); println("="^78)
println("""  Discriminator (KMSV p.50, "General case"): for genus 3 the canonical map is a closed
  embedding iff X is NOT hyperelliptic, and then f1,f2,f3 satisfy NO quadric.  If X WERE
  hyperelliptic the canonical map would be 2:1 onto a conic, so ker(Sym^2) would be 1.
  h^0(2K) = deg(2K) - g + 1 = 8 - 3 + 1 = 6 = the number of degree-2 monomials, so a
  non-hyperelliptic genus-3 curve must give ker(Sym^2) = 0.""")
MON2 = [(i,j,2-i-j) for i in 0:2 for j in 0:(2-i)]
Random.seed!(20260830)
NEV = 40
pts = [begin rr = BF(0.30)+BF(rand())*BF("0.66"); th = 2*PI_BF*BF(rand()); evalpt(RHO*rr*exp(CB(0,1)*th)) end for _ in 1:NEV]
A2m = Matrix{CB}(undef, NEV, length(MON2))
for (i,p) in enumerate(pts), (c,m) in enumerate(MON2)
    A2m[i,c] = p[1]^m[1]*p[2]^m[2]*p[3]^m[3]
end
kd, rk, rdrop, gp, ru, pn, lr, _ = kernel_dim(copy(A2m), FLOOR_EXP)
put("MU-H' NEGATIVE side: our curve, Sym^2 monomials", length(MON2))
put("  noise floor used: 10^(-D/2), D from the production cert", (FLOOR_EXP, pj.attained_D))
put("  pivot norms (log10)", pn)
put("  log10(sigma_j / sigma_1)", [round(x,digits=3) for x in lr])
put("  ABSOLUTE criterion: kernel dim = #pivots below the floor", kd)
put("  (largest-gap DROP detector would have said rank)", rdrop)
put("  ** the drop detector is inapplicable here (see DETECTOR NOTE) **", true)
put("  sigma_min / sigma_max", 10.0^lr[end])
put("MU-H' verdict on our curve: NOT hyperelliptic", kd == 0)

println()
println("""  POSITIVE control: the canonical image of a HYPERELLIPTIC genus-3 curve.  For
  y^2 = f(x) with deg f = 8 the canonical basis is (1, x, x^2) dx/y, so the canonical
  image lies on the conic F*H - G^2 = 0.  Feeding the SAME routine such data must return
  kernel dim 1 with exactly that relation.  (This is the discriminator's positive side;
  no second uniformisation is needed because the canonical image is all it looks at.)""")
Random.seed!(4711)
xs = [CB(BF(rand())*4-2, BF(rand())*4-2) for _ in 1:NEV]
AH = Matrix{CB}(undef, NEV, length(MON2))
for (i,x) in enumerate(xs)
    p = [CB(1), x, x*x]
    for (c,m) in enumerate(MON2); AH[i,c] = p[1]^m[1]*p[2]^m[2]*p[3]^m[3]; end
end
kdH, rkH, rdropH, gpH, ruH, pnH, lrH, KH = kernel_dim(copy(AH), FLOOR_EXP)
put("MU-H' POSITIVE side: hyperelliptic model (1,x,x^2)", (rkH, kdH))
put("  log10(sigma_j / sigma_1)", [round(x,digits=2) for x in lrH])
put("  sigma_min / sigma_max", 10.0^lrH[end])
put("  smallest pivot norm (log10)", pnH[end])
if kdH == 1
    v = KH[1,:] ./ KH[1, findfirst(==((0,2,0)), MON2)]
    put("  the detected conic (normalised at g^2)",
        [(MON2[c], round(Float64(real(v[c])),digits=12), round(Float64(imag(v[c])),digits=12)) for c in 1:length(MON2) if abs(v[c]) > 1e-20])
end
put("MU-H' discriminator has BOTH sides (fires / does not fire)", kd == 0 && kdH == 1)

println(); println("="^78)
println("[CAL-d] divisor gate on OUR model:  N vanishes at R_1, R_2")
println("="^78)
println("""  On our model the polar line is L : G = c_inf H.  It meets the quartic at P_0 (h = 0),
  at P_inf (F = 0) and at two residual points R_1, R_2.  div(44 (y-nu)^7)|_X = 7(P_0 + P_inf
  + R_1 + R_2), so div(phi) = 7P_0 - 7P_inf forces the numerator N to vanish at R_1 and R_2.
  This is the exact step-A3 test applied to OUR OWN numbers.""")
cI = CB(parse(BF,String(gj.cinf[1])), parse(BF,String(gj.cinf[2])))
MON4 = [Tuple(Int.(m)) for m in gj.quartic_mon]
qn = [CB(parse(BF,String(gj.quartic_re[i])), parse(BF,String(gj.quartic_im[i]))) for i in 1:length(MON4)]
# restrict the quartic to G = cI*H: coefficients of F^i
Acoef = zeros(CB, 5)
for (c,m) in enumerate(MON4); Acoef[m[1]+1] += qn[c]*cI^m[2]; end
put("Q|_{G=c_inf H}  coefficients [F^0..F^4]", [Float64(abs(x)) for x in Acoef])
put("  |F^4| and |F^0| (predicted 0)", (Float64(abs(Acoef[5])), Float64(abs(Acoef[1]))))
a3, a2, a1 = Acoef[4], Acoef[3], Acoef[2]
disc = sqrt(a2*a2 - 4*a3*a1)
Rroots = [(-a2+disc)/(2*a3), (-a2-disc)/(2*a3)]
put("  R_1, R_2 (F-coordinates)", [(Float64(real(r)), Float64(imag(r))) for r in Rroots])
MON7 = [Tuple(Int.(m)) for m in gj.N7_mon]
Nc = Dict(MON7[i] => CB(parse(BF,String(gj.N7_re[i])), parse(BF,String(gj.N7_im[i]))) for i in 1:length(MON7))
Nform(p) = sum(Nc[m]*p[1]^m[1]*p[2]^m[2]*p[3]^m[3] for m in MON7)
scaleN = maximum(abs.(collect(values(Nc))))
for (i,r) in enumerate(Rroots)
    p = [r, cI, CB(1)]
    nv = Nform(p)
    # normalise by the size of the individual terms so the cancellation is meaningful
    tsz = maximum([abs(Nc[m]*p[1]^m[1]*p[2]^m[2]*p[3]^m[3]) for m in MON7])
    put("  |N(R_$i)| / max term", Float64(abs(nv)/tsz))
    O["N_at_R$(i)_rel"] = Float64(abs(nv)/tsz)
end
# and the quartic really vanishes at R_i
for (i,r) in enumerate(Rroots)
    p = [r, cI, CB(1)]
    qv = sum(qn[c]*p[1]^m[1]*p[2]^m[2]*p[3]^m[3] for (c,m) in enumerate(MON4))
    tsz = maximum([abs(qn[c]*p[1]^m[1]*p[2]^m[2]*p[3]^m[3]) for (c,m) in enumerate(MON4)])
    put("  |Q(R_$i)| / max term (sanity)", Float64(abs(qv)/tsz))
end

println(); println("="^78)
println("[CAL-e] KMSV's own hyperelliptic test  y^2 + u(x) y = v(x)")
println("="^78)
println("""  KMSV p.49: put x = g/h, y = (dx/dw)/h and look for u of degree <= g+1 = 4 and v of
  degree <= 2g+2 = 8 with y^2 + u(x) y = v(x).  On a NON-hyperelliptic curve no such
  relation exists; the least-squares residual must stay of order 1.""")
# series derivative in v = w/rho:  d/dw = (1/rho) d/dv
function dser(a::Vector{CB})
    r = zeros(CB, length(a))
    for n in 2:length(a); r[n-1] = (n-1)*a[n]; end
    r ./ RHO
end
dG = dser(Gs)
Random.seed!(99001)
NP = 30
rows = Vector{Vector{CB}}(); rhs = CB[]
for _ in 1:NP
    rr = BF(0.30)+BF(rand())*BF("0.60"); th = 2*PI_BF*BF(rand())
    w = RHO*rr*exp(CB(0,1)*th)
    hh = evalS(Hs,w); gg = evalS(Gs,w)
    x = gg/hh
    # y = (dx/dw)/h  with x = g/h ; use quotient rule on the RESCALED series (the common
    # (1-w)^2 factor cancels in g/h but not in the derivative -- so use the true forms)
    fh = (1-w)^2*hh; fg = (1-w)^2*gg
    dfh = -2*(1-w)*hh + (1-w)^2*evalS(dser(Hs),w)
    dfg = -2*(1-w)*gg + (1-w)^2*evalS(dser(Gs),w)
    dx = (dfg*fh - fg*dfh)/(fh*fh)
    y = dx/fh
    push!(rows, vcat(CB[y*x^i for i in 0:4], CB[-x^j for j in 0:8]))
    push!(rhs, -y*y)
end
Amat = Matrix{CB}(undef, NP, 14)
for i in 1:NP, j in 1:14; Amat[i,j] = rows[i][j]; end
# normalise rows
for i in 1:NP
    s = max(abs(rhs[i]), maximum(abs.(@view Amat[i,:])))
    Amat[i,:] ./= s; rhs[i] /= s
end
# least squares by normal equations
NE = Amat'*Amat; nb = Amat'*rhs
sol = NE \ nb
res = Amat*sol - rhs
put("KMSV hyperelliptic test: least-squares residual (max)", Float64(maximum(abs.(res))))
put("KMSV hyperelliptic test: residual (rms)", Float64(sqrt(sum(abs2,res)/NP)))
put("  => no y^2 + u(x)y = v(x) relation (residual is O(1))", Float64(maximum(abs.(res))) > 1e-6)

open(joinpath(@__DIR__,"pilot2_ben3_h_extra_$(PTAG)_out.json"),"w") do io
    JSON3.pretty(io, O)
end
println("\nwrote pilot2_ben3_h_extra_$(PTAG)_out.json")
