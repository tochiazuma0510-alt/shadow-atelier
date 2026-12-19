# PILOT-1 ben5 -- Gamma side: re-run ben4's L5 echelon basis of S_12(Gamma) and export
# ALL N+1 coefficients (ben4's JSON kept only the first 12, which is not enough for the
# G-5 series identity).  Same scripts, same conventions, unchanged: this file only calls
# ben4's core/linalg and dumps the full coefficient vectors, at several N for stability.
include(joinpath(@__DIR__, "pilot1_ben4_L5_core.jl"))
include(joinpath(@__DIR__, "pilot1_ben4_L5_linalg.jl"))
using LinearAlgebra, Printf, JSON3

const PP   = CB(0,1)
const RHO  = BF("0.56")
const KWT  = 12
const RAD  = BF[BF("0.55"), BF("0.50")]
const OFF  = BF("0.1379")

Ns = length(ARGS) > 0 ? parse.(Int, ARGS) : [45, 60, 75, 90]

pool = gamma_pool(6, 120, PP)
R = Reduction(PP, pool)
println("gamma pool built: ", length(pool))

out = Dict{String,Any}()
for N in Ns
    t0 = time()
    A, maxwp, ntriv, nbad = build_A(R, KWT, N, RHO, RAD, 1.7, OFF)
    piv, pn, Rm = rrqr(A)
    r, gap = rank_from_gap(pn)
    d = size(A,2) - r
    K = kernel_basis(A, piv, Rm, r, size(A,2))
    E, epiv = echelonise(K)
    @printf("N=%3d rows=%3d rank=%3d dim=%d gap=%.3e pivots=%s maxwp=%.6f [%.0fs]\n",
            N, size(A,1), r, d, Float64(gap), string(epiv .- 1), Float64(maxwp), time()-t0)
    out[string(N)] = Dict(
        "N" => N, "rows" => size(A,1), "rank" => r, "dim" => d,
        "gap_ratio" => Float64(gap), "pivots" => epiv .- 1,
        "maxwp" => string(maxwp),
        "btilde_re" => [[string(real(E[bi, n+1])) for n in 0:N] for bi in 1:d],
        "btilde_im" => [[string(imag(E[bi, n+1])) for n in 0:N] for bi in 1:d])
    open(joinpath(@__DIR__, "pilot1_ben5_gamma_out.json"), "w") do io
        JSON3.pretty(io, Dict("k" => KWT, "rho" => string(RHO), "p" => "i",
                              "Ns_done" => sort(parse.(Int, collect(keys(out)))), "per_N" => out))
    end
    println("   ... wrote pilot1_ben5_gamma_out.json (Ns done so far)")
end
println("DONE")
