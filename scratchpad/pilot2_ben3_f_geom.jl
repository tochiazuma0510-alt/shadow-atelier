# PILOT-2 ben3 / CAL -- [CAL-b]/[CAL-d]: canonical embedding (plane quartic), the three
# totally-ramified points, and the Belyi map phi by Riemann-Roch linear algebra.
#
#   usage:  julia pilot2_ben3_f_geom.jl <prod_tag>
#
# NOTHING in this file reads the KMSV printed values.  The comparison happens later, in
# pilot2_ben3_g_match.py, from the JSON this file writes.
include(joinpath(@__DIR__, "pilot2_ben3_d_lib.jl"))

const PTAG = length(ARGS) >= 1 ? ARGS[1] : "k2N418"
const PRODJ = joinpath(@__DIR__, "pilot2_ben3_e_prod_$(PTAG)_out.json")
O = Dict{String,Any}()
put(k,v) = (O[k] = v; println(rpad(k,52), " ", v))

pj = JSON3.read(read(PRODJ, String))
const NDEG = pj.N
@assert pj.k == 2
@assert pj.dim_D2 == 3 "the production run did not give dim S_2 = 3"
E = [CB(parse(BF, String(pj.basis_re[i][j])), parse(BF, String(pj.basis_im[i][j])))
     for i in 1:3, j in 1:(NDEG+1)]
put("production tag", PTAG)
put("N", NDEG)
put("echelon pivots", collect(pj.echelon_pivots))
put("attained D (from the production cert)", pj.attained_D)
Fs = E[1,:]; Gs = E[2,:]; Hs = E[3,:]     # rescaled series  sum btilde_n v^n,  v = w/rho

# ---------------------------------------------------------------------------------------
# F1  canonical embedding: the unique quartic relation among f,g,h
# ---------------------------------------------------------------------------------------
println(); println("="^78); println("F1  [CAL-b] the plane quartic"); println("="^78)
function cauchy(a::Vector{CB}, b::Vector{CB}, m::Int)
    r = zeros(CB, m)
    @inbounds for i in 1:min(length(a), m)
        ai = a[i]; ai == 0 && continue
        for j in 1:min(length(b), m-i+1)
            r[i+j-1] += ai*b[j]
        end
    end
    r
end
const MSER = NDEG + 1
S1 = [Fs, Gs, Hs]
# all 15 degree-4 monomials, as (i,j,k) with i+j+k = 4  (exponents of f,g,h)
MON4 = [(i,j,4-i-j) for i in 0:4 for j in 0:(4-i)]
put("number of degree-4 monomials", length(MON4))
put("predicted h^0(4K) for genus 3", 4*(2*3-2) - 3 + 1)
put("predicted kernel dimension", length(MON4) - (4*(2*3-2) - 3 + 1))
monser = Dict{Tuple{Int,Int,Int},Vector{CB}}()
for m in MON4
    s = CB[CB(1)]
    for (idx,e) in enumerate(m), _ in 1:e
        s = cauchy(s, S1[idx], MSER)
    end
    monser[m] = s
end

# --- two independent constructions of the same kernel ------------------------------------
# (E) EVALUATION rows: the quartic relation holds at every point of X, so a row is the 15
#     monomial VALUES at a sample point.  Uses the series only through function values,
#     which the held-out automorphy test certified to ~1e-18.
# (C) COEFFICIENT rows: the relation holds coefficient by coefficient in v.  Row n uses
#     btilde_0..btilde_n.  Accurate at LOW n, degraded at high n (ben2 only certified the
#     stability of the leading 20 coefficients), so a truncation index M is a real
#     parameter here -- it is scanned and reported, not tuned silently.
evalpt0(w) = [evalS(Fs,w), evalS(Gs,w), evalS(Hs,w)]
function kernel_from(A)
    for n in 1:size(A,1)
        nr = sqrt(sum(abs2, @view A[n,:])); nr > 0 && (A[n,:] ./= nr)
    end
    piv, pn, Rm = rrqr_fast(A)
    r, g, ru = rank_from_largest_gap(pn)
    (r, g, ru, pn, (length(MON4) - r == 1) ? kernel_basis(A, piv, Rm, r, length(MON4)) : zeros(CB,0,0))
end
# (E)
Random.seed!(31337)
NEV = 60
evpts = CB[]
for t in 1:NEV
    rr = BF(0.30) + BF(rand())*BF("0.66"); th = 2*PI_BF*BF(rand())
    push!(evpts, RHO*rr*exp(CB(0,1)*th))
end
AE = Matrix{CB}(undef, NEV, length(MON4))
for (i,w) in enumerate(evpts)
    p = evalpt0(w)
    for (c,m) in enumerate(MON4); AE[i,c] = p[1]^m[1]*p[2]^m[2]*p[3]^m[3]; end
end
rE, gE, ruE, pnE, KE = kernel_from(copy(AE))
put("F1(E) evaluation rows", NEV)
put("F1(E) pivot norms (log10)", [round(Float64(log10(x)), digits=2) for x in pnE])
put("F1(E) rank / kernel dim", (rE, length(MON4)-rE))
put("F1(E) gap ratio / runner-up", (Float64(gE), Float64(ruE)))
# (C) scan over the coefficient-row cutoff
cscan = Any[]
KCbest = nothing
for M in [20, 30, 40, 60, 100, 200, MSER-1]
    A = Matrix{CB}(undef, M+1, length(MON4))
    for (c,m) in enumerate(MON4), n in 1:M+1; A[n,c] = monser[m][n]; end
    r, g, ru, pn, KC = kernel_from(A)
    push!(cscan, Dict("M"=>M, "rank"=>r, "kdim"=>length(MON4)-r, "gap"=>Float64(g),
                      "runner"=>Float64(ru), "last_pivot_log10"=>round(Float64(log10(pn[end])),digits=2)))
    @printf("  F1(C) M=%4d  rank=%2d kdim=%d  gap=%.4e runner=%.3f  last pivot 1e%.2f\n",
            M, r, length(MON4)-r, Float64(g), Float64(ru), Float64(log10(pn[end])))
    M == 40 && (global KCbest = KC)
end
O["F1_coefficient_row_scan"] = cscan
@assert size(KE,1) == 1 "evaluation kernel is not 1-dimensional"
q = KE[1,:]
r4, g4, ru4, pn4 = rE, gE, ruE, pnE
put("F1 kernel taken from", "EVALUATION rows (E)")
put("F1 rank (largest-gap)", r4)
put("F1 kernel dim", length(MON4) - r4)
put("F1 gap ratio", Float64(g4))
put("F1 runner-up ratio", Float64(ru4))
if KCbest !== nothing && size(KCbest,1) == 1
    a = q ./ q[findfirst(==((3,0,1)), MON4)]
    b = KCbest[1,:] ./ KCbest[1,findfirst(==((3,0,1)), MON4)]
    put("F1 (E) vs (C,M=40) agreement (max |diff|)", Float64(maximum(abs.(a .- b))))
    O["F1_E_vs_C_agreement"] = Float64(maximum(abs.(a .- b)))
end
# normalise: divide by the coefficient of f^3 h  (KMSV prints 11 there)
i_f3h = findfirst(==((3,0,1)), MON4)
qn = q ./ q[i_f3h]
println("  our quartic, normalised so that coeff(f^3 h) = 1:")
for (c,m) in enumerate(MON4)
    abs(qn[c]) > 1e-25 && @printf("    f^%dg^%dh^%d : % .30f  %+.30f i\n", m[1],m[2],m[3],
                                  Float64(real(qn[c])), Float64(imag(qn[c])))
end
supp = [m for (c,m) in enumerate(MON4) if abs(qn[c]) > 1e-20]
put("F1 monomial support (|coeff| > 1e-20)", supp)
put("F1 support size", length(supp))
put("F1 odd-in-g monomials present", [m for m in supp if m[2] % 2 == 1])
put("F1 max |coeff| among the 7 absent monomials",
    maximum([Float64(abs(qn[c])) for (c,m) in enumerate(MON4) if !(m in supp)]; init=0.0))
O["quartic_mon"] = [collect(m) for m in MON4]
O["quartic_re"] = [string(real(x)) for x in qn]
O["quartic_im"] = [string(imag(x)) for x in qn]

# s-free ratios (see step A6): coefficients within one (j+2k) weight class
println(); println("  s-free ratios (independent of the diag(1,s,s^2) gauge):")
cls = Dict{Int,Vector{Int}}()
for (c,m) in enumerate(MON4)
    abs(qn[c]) > 1e-20 && push!(get!(cls, m[2]+2*m[3], Int[]), c)
end
ratios = Dict{String,Any}()
for wgt in sort(collect(keys(cls)))
    idxs = cls[wgt]
    b = idxs[1]
    for c in idxs[2:end]
        r = qn[c]/qn[b]
        key = "$(MON4[c])/$(MON4[b])"
        ratios[key] = [string(real(r)), string(imag(r))]
        @printf("    weight %d : %-22s = % .25f %+.25f i\n", wgt, key, Float64(real(r)), Float64(imag(r)))
    end
end
O["s_free_ratios"] = ratios

# ---------------------------------------------------------------------------------------
# F2  the three totally ramified points, from the FD vertices
# ---------------------------------------------------------------------------------------
println(); println("="^78); println("F2  P_0, P_1, P_inf  (7-fold internal redundancy)"); println("="^78)
evalpt(w) = [evalS(Fs,w), evalS(Gs,w), evalS(Hs,w)]
function proj_normalise(p)
    i = argmax(abs.(p))
    p ./ p[i], i
end
function vertex_point(zv, name)
    pts = Vector{Vector{CB}}()
    for j in 0:DEG-1
        z = mob(mpow(delta_a,j), zv)
        push!(pts, evalpt(wco(z)))
    end
    # projective comparison against the first
    ref = pts[1]
    i0 = argmax(abs.(ref))
    spread = 0.0
    for p in pts
        pn = p ./ p[i0]; rn = ref ./ ref[i0]
        spread = max(spread, Float64(maximum(abs.(pn - rn))))
    end
    pn = ref ./ ref[i0]
    println("  $name : projective coords (normalised at slot $i0)")
    for t in 1:3
        @printf("      %s = % .25f %+.25f i\n", "FGH"[t], Float64(real(pn[t])), Float64(imag(pn[t])))
    end
    @printf("      7-fold spread over the delta_a-orbit: %.3e\n", spread)
    (pn, spread)
end
p0v, sp0 = vertex_point(P, "P_0 (z_a, over 0)")
p1v, sp1 = vertex_point(Z_B, "P_1 (z_b, over 1)")
pIv, spI = vertex_point(Z_C, "P_inf (z_c, over inf)")
put("F2 spread P_0 / P_1 / P_inf", (sp0, sp1, spI))
put("F2 P_0 == (1:0:0)", (Float64(abs(p0v[2])), Float64(abs(p0v[3]))))
put("F2 |F(P_1)| (predicted 0)", Float64(abs(p1v[1] / p1v[3])))
put("F2 |F(P_inf)| (predicted 0)", Float64(abs(pIv[1] / pIv[3])))
c1 = p1v[2]/p1v[3]; cI = pIv[2]/pIv[3]
@printf("  c_1   = G/H at P_1   = % .25f %+.25f i\n", Float64(real(c1)), Float64(imag(c1)))
@printf("  c_inf = G/H at P_inf = % .25f %+.25f i\n", Float64(real(cI)), Float64(imag(cI)))
put("F2 c_1 + c_inf (predicted 0)", Float64(abs(c1 + cI)))
O["P0"] = [[string(real(x)), string(imag(x))] for x in p0v]
O["P1"] = [[string(real(x)), string(imag(x))] for x in p1v]
O["Pinf"] = [[string(real(x)), string(imag(x))] for x in pIv]
O["c1"] = [string(real(c1)), string(imag(c1))]
O["cinf"] = [string(real(cI)), string(imag(cI))]
O["vertex_spreads"] = [sp0, sp1, spI]
# curve check: do the three points satisfy our quartic?
function qeval(qc, p)
    s = CB(0)
    for (c,m) in enumerate(MON4)
        s += qc[c]*p[1]^m[1]*p[2]^m[2]*p[3]^m[3]
    end
    s
end
put("F2 |Q(P_0)| , |Q(P_1)| , |Q(P_inf)|",
    (Float64(abs(qeval(qn,p0v))), Float64(abs(qeval(qn,p1v))), Float64(abs(qeval(qn,pIv)))))

# ---------------------------------------------------------------------------------------
# F3  the Belyi map phi, by fibre conditions + a 7-fold zero at P_0
# ---------------------------------------------------------------------------------------
println(); println("="^78); println("F3  [CAL-d] phi = N / (G - c_inf H)^7"); println("="^78)
println("""  ansatz (KMSV shape): N = P2(G,H) F^2 + P1(G,H) F + P0(G,H), deg P2=5, P1=6, P0=7,
  i.e. the 21 monomials of degree 7 with F-degree <= 2.  This subspace meets Q*(deg 3)
  only in 0, so no spurious kernel.
  conditions:
    (i)  ord_{v=0} N >= 14   -- phi has a zero of order 7 at P_0 and (G-c_inf H)^7 has
         ord 7 there (ord F,G,H = 0,1,2), so ord N = 14.   [14 equations]
    (ii) phi is Delta-invariant, hence CONSTANT on each set {delta_a^j z}_{j=0..6}, which
         is a full fibre of the degree-7 map.  For each sample z this gives 6 equations
         N(p_j) D(p_0) - N(p_0) D(p_j) = 0, linear in N.   [6 per sample]
  Neither condition uses the printed answer.""")
MON7 = [(a, b, 7-a-b) for a in 0:2 for b in 0:(7-a)]
put("F3 ansatz monomials (F-degree <= 2)", length(MON7))
# series of each degree-7 monomial
mon7ser = Dict{Tuple{Int,Int,Int},Vector{CB}}()
for m in MON7
    s = CB[CB(1)]
    for (idx,e) in enumerate(m), _ in 1:e
        s = cauchy(s, S1[idx], MSER)
    end
    mon7ser[m] = s
end
rowsC = Vector{Vector{CB}}()
for n in 1:14                                  # ord >= 14  <=>  coefficients v^0..v^13 vanish
    push!(rowsC, CB[mon7ser[m][n] for m in MON7])
end
nord = length(rowsC)
# fibre conditions
Random.seed!(20260829)
Dform(p) = (p[2] - cI*p[3])^7
NSAMP = 8
for t in 1:NSAMP
    # a point in the interior of the kite: convex-ish combination in the disc coordinate
    r = BF(0.25) + BF(rand())*BF("0.55"); th = 2*PI_BF*BF(rand())/DEG - PI_BF/DEG
    z0 = zco(RHO*r*exp(CB(0,1)*th))
    ps = [evalpt(wco(mob(mpow(delta_a,j), z0))) for j in 0:DEG-1]
    Ds = [Dform(p) for p in ps]
    Ms = [CB[mon7ser[m][1] for m in MON7] for _ in 1:1]      # placeholder
    Nrows = [CB[p[1]^m[1]*p[2]^m[2]*p[3]^m[3] for m in MON7] for p in ps]
    for j in 2:DEG
        push!(rowsC, Nrows[j].*Ds[1] .- Nrows[1].*Ds[j])
    end
end
AF = Matrix{CB}(undef, length(rowsC), length(MON7))
for (i,r) in enumerate(rowsC)
    nr = sqrt(sum(abs2, r)); AF[i,:] = nr > 0 ? r ./ nr : r
end
put("F3 condition matrix size (ord rows + fibre rows)", (size(AF), nord, size(AF,1)-nord))
pivF, pnF, RmF = rrqr_fast(AF)
rF, gF, ruF = rank_from_largest_gap(pnF)
put("F3 rank (largest-gap)", rF)
put("F3 kernel dim", length(MON7) - rF)
put("F3 gap ratio", Float64(gF))
put("F3 runner-up ratio", Float64(ruF))
put("F3 pivot norms (log10)", [round(Float64(log10(x)),digits=2) for x in pnF])
KF = kernel_basis(AF, pivF, RmF, rF, length(MON7))
put("F3 kernel rows", size(KF,1))
if size(KF,1) == 1
    Nv = KF[1,:]
    Ncoef = Dict(MON7[i] => Nv[i] for i in 1:length(MON7))
    Nform(p) = sum(Ncoef[m]*p[1]^m[1]*p[2]^m[2]*p[3]^m[3] for m in MON7)
    # normalise so that phi(P_1) = 1
    phi_raw(p) = Nform(p)/Dform(p)
    scale = phi_raw(p1v)
    @printf("  phi_raw(P_1) = % .20e %+.20e i   (dividing by it fixes the normalisation)\n",
            Float64(real(scale)), Float64(imag(scale)))
    for m in MON7; Ncoef[m] = Ncoef[m]/scale; end
    phi(p) = sum(Ncoef[m]*p[1]^m[1]*p[2]^m[2]*p[3]^m[3] for m in MON7)/Dform(p)
    put("F3 phi(P_1) after normalisation", (Float64(real(phi(p1v))), Float64(imag(phi(p1v)))))
    # independent held-out fibre check
    function heldout_fibre(nt)
        Random.seed!(777); wst = 0.0
        for t in 1:nt
            r = BF(0.2) + BF(rand())*BF("0.6"); th = 2*PI_BF*BF(rand())/DEG - PI_BF/DEG
            z0 = zco(RHO*r*exp(CB(0,1)*th))
            vals = [phi(evalpt(wco(mob(mpow(delta_a,j), z0)))) for j in 0:DEG-1]
            m0 = maximum(abs.(vals))
            wst = max(wst, Float64(maximum(abs.(vals .- vals[1]))/m0))
        end
        wst
    end
    put("F3 held-out fibre constancy (max relative spread)", heldout_fibre(6))
    # zero of order 7 at P_0: evaluate phi along the series near v=0
    ords = Float64[]
    for rr in [BF("0.02"), BF("0.01"), BF("0.005")]
        p = evalpt(CB(RHO*rr))
        push!(ords, Float64(abs(phi(p))))
    end
    put("F3 |phi| at |v| = 0.02, 0.01, 0.005", ords)
    put("F3 observed vanishing order (log ratio)",
        (log(ords[1]/ords[2])/log(2.0), log(ords[2]/ords[3])/log(2.0)))
    # the printed shape: p2 deg 4 in y (no constant), p1 deg 6 (no y^5, no constant), p0 deg 7
    println("  our N coefficients in the (F^a G^b H^c) basis, normalised at f^2 g^4 h^-... :")
    # report all, normalised by the largest
    mx = maximum(abs.(collect(values(Ncoef))))
    O["N7_mon"] = [collect(m) for m in MON7]
    O["N7_re"] = [string(real(Ncoef[m])) for m in MON7]
    O["N7_im"] = [string(imag(Ncoef[m])) for m in MON7]
    for m in MON7
        v = Ncoef[m]
        @printf("    F^%dG^%dH^%d : % .20e %+.20e i%s\n", m[1],m[2],m[3],
                Float64(real(v)), Float64(imag(v)), abs(v)/mx < 1e-18 ? "   [~0]" : "")
    end
    O["N7_near_zero"] = [collect(m) for m in MON7 if abs(Ncoef[m])/mx < 1e-18]
    put("F3 near-zero N coefficients", O["N7_near_zero"])
    O["phi_ok"] = true
    O["phi_denominator_c"] = [string(real(cI)), string(imag(cI))]
else
    O["phi_ok"] = false
end

open(joinpath(@__DIR__,"pilot2_ben3_f_geom_$(PTAG)_out.json"),"w") do io
    JSON3.pretty(io, O)
end
println("\nwrote pilot2_ben3_f_geom_$(PTAG)_out.json")
