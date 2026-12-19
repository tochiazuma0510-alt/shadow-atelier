# PILOT-1 ben5 -- step 0: the TARGET side (LMFDB / BelyiDB published Belyi map).
#
# In-repo stock (cloned by ben1): scratchpad/BelyiDB_repo/belyi_db/9/
#   9T27-[7,2,3]-711-22221-333-g0.m   == LMFDB 9T27-7.1.1_2.2.2.2.1_3.3.3-a
#
# This script PARSES the Magma source (no hand transcription of any coefficient),
# rebuilds N(X), D(X) in QQ[X] exactly, and machine-verifies the passport.
# It also machine-checks the permutation-triple relation convention (identity vs T-b).

using Nemo, Printf, JSON3, SHA

const REPO = normpath(joinpath(@__DIR__, ".."))
const MFILE = joinpath(REPO, "scratchpad", "BelyiDB_repo", "belyi_db", "9",
                       "9T27-[7,2,3]-711-22221-333-g0.m")

sha16(path) = bytes2hex(SHA.sha256(read(path)))[1:16]

src = read(MFILE, String)
println("target source     : ", MFILE)
println("target source sha16: ", sha16(MFILE))

# ---- parse the "phi1 := KX1!((NUM)/(DEN));" line -----------------------------------------
m = match(r"phi1\s*:=\s*KX1!\(\((.*)\)/\((.*)\)\);", src)
m === nothing && error("could not locate phi1 in the Magma source")
numstr, denstr = m.captures[1], m.captures[2]
println("\nparsed numerator string : ", numstr)
println("parsed denominator string: ", denstr)

R, X = polynomial_ring(QQ, "X")

# Magma polynomial text -> QQ[X].  Terms are  [+-] c/d * x^e  |  [+-] c/d * x  |  [+-] c/d
function parse_poly(s::AbstractString)
    s = replace(s, " " => "")
    # split into signed terms
    terms = String[]
    buf = IOBuffer(); atstart = true
    for ch in s
        if (ch == '+' || ch == '-') && !atstart
            push!(terms, String(take!(buf)))
        end
        print(buf, ch); atstart = false
    end
    push!(terms, String(take!(buf)))
    p = zero(R)
    for t in terms
        isempty(t) && continue
        sgn = 1
        if startswith(t, "-"); sgn = -1; t = t[2:end]
        elseif startswith(t, "+"); t = t[2:end]; end
        # exponent
        e = 0
        if occursin("x^", t)
            i = findfirst("x^", t)
            e = parse(Int, t[(last(i)+1):end])
            t = t[1:(first(i)-1)]
        elseif occursin("x", t)
            e = 1
            i = findfirst("x", t)
            t = t[1:(first(i)-1)]
        end
        t = rstrip(t, '*')
        c = isempty(t) ? QQ(1) : (occursin("/", t) ?
              (a = split(t, "/"); QQ(parse(BigInt, a[1]), parse(BigInt, a[2]))) :
              QQ(parse(BigInt, t)))
        p += sgn*c*X^e
    end
    p
end

N = parse_poly(numstr)
D = parse_poly(denstr)
println("\nN(X) = ", N)
println("D(X) = ", D)
println("deg N = ", degree(N), "   deg D = ", degree(D))

# ---- passport verification of phi_L = N/D (LMFDB labelling: 7.1.1 / 2.2.2.2.1 / 3.3.3) ---
println("\n=== passport of phi_L = N/D  (LMFDB labelling) ===")
mults(f) = sort([e for (_, e) in factor(f)], rev = true)
println("  factorisation of N     (over t=0)  : ", factor(N),      "   multiplicities ", mults(N))
println("  factorisation of N - D (over t=1)  : ", factor(N - D),  "   multiplicities ", mults(N - D))
println("  factorisation of D     (over t=inf): ", factor(D),      "   multiplicities ", mults(D))

# ---- our-normalisation target  Phi_L := D/(D-N)  (i.e. nu^{-1} o phi_L, nu(z)=(z-1)/z) ----
# engine phi has 3.3.3 over 0, 7.1.1 over 1, 2.2.2.2.1 over inf.
PL_num = D
PL_den = D - N
println("\n=== Phi_L := D/(D-N)  =  1/(1 - phi_L)  =  nu^{-1}(phi_L),  nu(z) = (z-1)/z ===")
println("  zeros    (over 0)   : ", factor(PL_num),          "  multiplicities ", mults(PL_num))
println("  Phi_L-1  (over 1)   : ", factor(PL_num-PL_den),   "  multiplicities ", mults(PL_num-PL_den))
println("  poles    (over inf) : ", factor(PL_den),          "  multiplicities ", mults(PL_den))

# the three simple roots of the cubic q with D = c*q^3  -> candidate images of our w=0 point
Dfac = factor(D)
qs = [f for (f, e) in Dfac if e == 3]
@assert length(qs) == 1 "D is not c * (cubic)^3"
qcub = qs[1]
println("\n  cubic q with D = c*q^3 : ", qcub, "   (deg ", degree(qcub), ")")
println("  q irreducible over Q ? ", length(collect(factor(qcub))) == 1 && first(collect(factor(qcub)))[2] == 1)

# ---- permutation triple: relation-convention check (identity vs T-b) ---------------------
println("\n=== permutation triple relation convention (BelyiDB / ben1 lam1,lam2,lam3) ===")
lam1 = [2,6,5,4,1,9,7,3,8]; lam2 = [6,4,7,2,8,1,3,5,9]; lam3 = [8,6,5,2,7,4,3,9,1]
comp(p,q) = [q[p[i]] for i in 1:9]           # left_to_right, i^(pq) = (i^p)^q
inv9(p) = (r = similar(p); for i in 1:9; r[p[i]] = i; end; r)
id9 = collect(1:9)
println("  lam3*lam2*lam1 == id ? ", comp(comp(lam3,lam2),lam1) == id9, "   (KMSV relation sigma_inf sigma_1 sigma_0 = 1)")
println("  lam1*lam2*lam3 == id ? ", comp(comp(lam1,lam2),lam3) == id9, "   (LMFDB relation sigma_0 sigma_1 sigma_inf = 1)")
println("  T-b test: lam3^-1*lam2^-1*lam1^-1 == id ? ",
        comp(comp(inv9(lam3),inv9(lam2)),inv9(lam1)) == id9)
println("  T-a test: lam1*lam2*lam3 == id (i.e. (sigma_0,sigma_1,sigma_inf)=(lam3,lam2,lam1)) ? ",
        comp(comp(lam1,lam2),lam3) == id9)
# cycle-type of a permutation
function ctype(p)
    seen = falses(9); out = Int[]
    for i in 1:9
        seen[i] && continue
        l = 0; j = i
        while !seen[j]; seen[j] = true; j = p[j]; l += 1; end
        push!(out, l)
    end
    sort(out, rev = true)
end
println("  cycle types: lam1 ", ctype(lam1), "  lam2 ", ctype(lam2), "  lam3 ", ctype(lam3))
println("  BelyiDB stored triple == ben1 lam triple ? ",
        occursin("[ 2, 6, 5, 4, 1, 9, 7, 3, 8 ]", src) &&
        occursin("[ 6, 4, 7, 2, 8, 1, 3, 5, 9 ]", src) &&
        occursin("[ 8, 6, 5, 2, 7, 4, 3, 9, 1 ]", src))

# ---- export exact coefficients for downstream scripts ------------------------------------
tostr(p) = [string(coeff(p, i)) for i in 0:degree(p)]
open(joinpath(@__DIR__, "pilot1_ben5_target_out.json"), "w") do io
    JSON3.pretty(io, Dict(
      "source_file" => relpath(MFILE, REPO), "source_sha16" => sha16(MFILE),
      "N_coeffs_lowfirst" => tostr(N), "D_coeffs_lowfirst" => tostr(D),
      "PhiL_num_coeffs" => tostr(PL_num), "PhiL_den_coeffs" => tostr(PL_den),
      "qcubic_coeffs"   => tostr(qcub),
      "mult_N" => mults(N), "mult_NmD" => mults(N-D), "mult_D" => mults(D),
      "lam_relation_ltr_lam3lam2lam1_is_id" => comp(comp(lam3,lam2),lam1) == id9,
      "lam_relation_lam1lam2lam3_is_id"     => comp(comp(lam1,lam2),lam3) == id9))
end
println("\nwrote pilot1_ben5_target_out.json ; DONE")
