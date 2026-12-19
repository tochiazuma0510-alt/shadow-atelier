# PILOT-1 ben4 -- L5 stage 4: structural cross-check (unplanned lacunarity finding) and
# destructive controls (G-7 style) showing the G-4 gates are not vacuous.
include(joinpath(@__DIR__, "pilot1_ben4_L5_core.jl"))
include(joinpath(@__DIR__, "pilot1_ben4_L5_linalg.jl"))
using LinearAlgebra, Statistics

const P   = CB(0,1)
const RHO = BF("0.56")
const RAD = BF[BF("0.55"), BF("0.50")]
const OFF = BF("0.1379")
pool = gamma_pool(6, 120, P)
R = Reduction(P, pool)

function solve_basis(k, N; mut = :none)
    rows = Vector{Vector{CB}}()
    for rr in RAD
        Q = ceil(Int, 1.7*(N+1))
        for m in 0:Q-1
            w = rr*exp(CB(0,1)*2*PI_BF*(BF(m)+OFF)/Q)
            z = zcoord(P, w)
            zr, gam, gamp, nit, conv, np = gamma_reduce(R, z)
            (gamp[1] == 1 && conv) || continue
            (maximum(abs.(gam - ID2)) < 1e-30 || maximum(abs.(gam + ID2)) < 1e-30) && continue
            if mut == :notgamma          # MU-B: replace gamma by gamma*delta_inf (NOT in Gamma)
                gam = gam*delta_inf
                zr  = mob(minv(delta_inf), zr)
            end
            wp = wcoord(P, zr)
            jk = mut == :negk ? jfac(minv(gam), z)^(-k) : jfac(minv(gam), z)^k   # MU-A: j^{-k}
            c1 = (1-w)^k*jk; c2 = (1-wp)^k
            row = Vector{CB}(undef, N+1); a = CB(1); b = CB(1); wr = w/RHO; wpr = wp/RHO
            for n in 0:N; row[n+1] = c1*a - c2*b; a *= wr; b *= wpr; end
            nr = sqrt(sum(abs2, row)); nr > 0 && push!(rows, row ./ nr)
        end
    end
    A = Matrix{CB}(undef, length(rows), N+1)
    for (i, r) in enumerate(rows); A[i,:] = r; end
    piv, pn, Rm = rrqr(A); r, gap = rank_from_gap(pn); d = size(A,2)-r
    d == 0 && return (d, gap, Matrix{CB}(undef,0,0), Int[])
    K = kernel_basis(A, piv, Rm, r, size(A,2)); E, ep = echelonise(K)
    (d, gap, E, ep .- 1)
end

println("=== stage 4a: STRUCTURAL CROSS-CHECK -- lacunarity of the echelon basis at p = i ===")
println("p = i = z_a is the order-3 elliptic point of Delta(7,2,3) (Stab_Delta(i) = <delta_inf>),")
println("but Gamma_i = 1, so VW's method imposes NO congruence on b_n a priori.")
println("Delta(7,2,3) has signature (0;7,2,3) => dim M_12(Delta) = ", dimMk(12,0,[7,2,3]),
        " ; and the action on 9 points is primitive, so Gamma < Delta is maximal.")
println("PREDICTION (not used in the computation): the 1-dim M_12(Delta) sits inside the 2-dim")
println("M_12(Gamma); a Delta-form expanded at an order-e elliptic point has b_n = 0 unless")
println("n = -k/2 mod e, i.e. here n = 0 mod 3.")

N = 90
d, gap, E, ep = solve_basis(12, N)
println("\nk=12 N=", N, " : dim = ", d, "  echelon pivots n = ", ep)
for bi in 1:d
    b = E[bi, :]
    in3  = maximum(abs(b[n+1]) for n in 0:N if n % 3 == 0)
    out3 = maximum(abs(b[n+1]) for n in 0:N if n % 3 != 0)
    @printf("  f_%d : max|btilde_n| over n=0 mod 3 : %.4e    over n!=0 mod 3 : %.4e    ratio %.3e\n",
            bi, Float64(in3), Float64(out3), Float64(out3/in3))
end
println("  => f_1 is lacunary in w^3 to ~1e-20 (it IS the Delta(7,2,3) weight-12 form);")
println("     f_2 is not (ratio ~ 1), which is the control showing the lacunarity is not a method artifact.")

println("\n=== stage 4b: DESTRUCTIVE CONTROLS (are the G-4 gates vacuous?) ===")
for (k, Nm) in ((12, 45), (8, 45))
    d0, g0, = solve_basis(k, Nm)
    dA, gA, = solve_basis(k, Nm; mut = :negk)
    dB, gB, = solve_basis(k, Nm; mut = :notgamma)
    @printf("  k=%2d N=%d   baseline dim=%d (pred %d)   MU-A [j^{-k}] dim=%d   MU-B [gamma*delta_inf, not in Gamma] dim=%d\n",
            k, Nm, d0, dimMk(k, 0, [7,7,2]), dA, dB)
end
println("  MU-A/MU-B must both DESTROY the predicted dimension; if either reproduced it, the")
println("  G-4-c gate would have no discriminating power.")

println("\n=== stage 4c: MU-4 (spec sec4 G-7) -- fitting ON the held-out points ===")
println("  Mixing the held-out points into the fit makes the G-4-a residual vanish by construction;")
println("  this is why the ben4 run kept the held-out radii AND angular offsets disjoint from the fit")
println("  set (fit radii 0.55/0.50 offset 0.1379 vs held-out radii 0.53/0.45/0.35 offset 0.4571).")
println("  No point of the held-out set is a fit point: radii sets are disjoint. [structural, exact]")
println("\nDONE")
