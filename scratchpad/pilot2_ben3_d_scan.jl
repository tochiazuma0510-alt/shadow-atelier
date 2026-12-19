# PILOT-2 ben3 / CAL -- [CAL-a] dimension scan + the Delta-side lacunarity structure gate.
#   usage: julia pilot2_ben3_d_scan.jl
include(joinpath(@__DIR__, "pilot2_ben3_d_lib.jl"))

O = Dict{String,Any}()
put(k,v) = (O[k] = v; println(rpad(k,50), " ", v))

println("="^78); println("[CAL-a]  dim S_k(Gamma) for genus 3, torsion-free"); println("="^78)
put("band (FD inradius, rho]", (Float64(RIN), Float64(RHO)))
put("band ratio inradius/rho", Float64(RIN/RHO))
put("fit radii (fractions of rho)", Float64.(FIT_FRAC))
put("held-out radius fraction", Float64(HOLD_FRAC))
put("predicted dim S_k, k=2,4,6,8", [dimSk(k) for k in [2,4,6,8]])
put("predicted dim M_k(Delta), k=2,4,6,8,10", [dimMkDelta(k) for k in [2,4,6,8,10]])

runs = Any[]
for (k, N) in [(2,180), (4,220), (6,280), (8,340)]
    t0 = time()
    r = solve_basis(fit_points(N), k, N)
    el = time()-t0
    pred = dimSk(k)
    row = Dict("k"=>k, "N"=>N, "dim_D2_largestgap"=>r.dim, "dim_D1_threshold"=>r.dim_D1,
               "predicted"=>pred, "match_D2"=>(r.dim==pred), "match_D1"=>(r.dim_D1==pred),
               "gap_ratio"=>Float64(r.gap), "runner_up"=>Float64(r.runner),
               "pivots"=>r.pivots, "rows"=>r.rows, "ntriv"=>r.ntriv, "seconds"=>el)
    push!(runs, row)
    @printf("  k=%2d N=%3d  D2 dim=%2d (pred %2d) %s   D1 dim=%2d %s  gap=%.3e runner=%.3f  piv=%s  [%.0f s]\n",
            k, N, r.dim, pred, r.dim==pred ? "OK " : "XX ", r.dim_D1,
            r.dim_D1==pred ? "OK " : "XX ", Float64(r.gap), Float64(r.runner),
            string(r.pivots), el)
    if k == 2
        O["k2_scan_echelon_pivots"] = r.pivots
    end
    if k == 6
        # [CAL-e-structure]  M_6(Delta) is 1-dimensional; a Delta-form seen inside S_6(Gamma)
        # must be lacunary with support in a single residue class mod 7 (ben2's [G4'-e]).
        best = nothing
        for i in 1:size(r.E,1)
            v = r.E[i,:]
            nz = [abs(v[n+1]) for n in 0:min(120, length(v)-1)]
            mx = maximum(nz)
            for res in 0:NN-1
                off = maximum([nz[n+1] for n in 0:min(120,length(v)-1) if n % NN != res]; init=0.0*mx)
                on  = maximum([nz[n+1] for n in 0:min(120,length(v)-1) if n % NN == res]; init=0.0*mx)
                if on > 0 && (best === nothing || off/on < best[3])
                    best = (i, res, Float64(off/on), Float64(on))
                end
            end
        end
        put("k=6 most lacunary basis vector (idx,res,off/on)", best)
        O["k6_lacunary"] = best === nothing ? nothing : [best[1], best[2], best[3], best[4]]
    end
end
O["dimension_scan"] = runs
allD2 = all(r["match_D2"] for r in runs)
allD1 = all(r["match_D1"] for r in runs)
put("[CAL-a] all weights match (D2 largest-gap)", allD2)
put("  (D1 threshold detector, reported only)", allD1)

open(joinpath(@__DIR__,"pilot2_ben3_d_scan_out.json"),"w") do io
    JSON3.pretty(io, O)
end
println("\nwrote pilot2_ben3_d_scan_out.json")
