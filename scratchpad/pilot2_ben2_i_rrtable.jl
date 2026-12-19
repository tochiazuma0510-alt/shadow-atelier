# PILOT-2 ben2 / step I -- the Riemann-Roch tables that the ben2 gates are compared against,
# emitted by the same code the gates use (no hand-transcribed dimension anywhere).
#   Gamma' : torsion-free cocompact, genus 4   (ben1 [G1'-e]: 2g-2 = 6)
#   Delta(9,9,9) : genus 0, three cone points of order 9  -- supplies the [G4'-e] prediction
include(joinpath(@__DIR__, "pilot2_ben2_lib.jl"))
println("=== PILOT-2 ben2 / step I : Riemann-Roch tables ===")
ks = [2,4,6,8,10,12]
println("Gamma' (g=4, no elliptic points):")
for k in ks
    @printf("  k=%2d : deg L_k = %3d   dim S_k(Gamma') = %2d   [3(k-1) for even k>=4 : %d]\n",
            k, degLk(k,GX,Int[]), dimSk(k), k>=4 ? 3*(k-1) : -1)
end
println("Delta(9,9,9) (g=0, cone orders [9,9,9]):")
for k in ks
    @printf("  k=%2d : deg L_k = %3d   dim M_k(Delta) = %d\n", k, degLk(k,0,DELTA_ES), dimMkDelta(k))
end
k6 = dimMkDelta(6)
resid = mod(-div(6,2), 9)
println("\n[G4'-e] prediction (pre-registered, spec sec.4.2):")
println("  dim M_6(Delta(9,9,9)) = ", k6, "  -> exactly one line of S_6(Gamma') (dim ", dimSk(6),
        ") is a Delta-form")
println("  expanded at the order-9 elliptic point p = z_a it must satisfy b_n = 0 unless")
println("  n = -k/2 = ", resid, " (mod 9)  -> 1/9 lacunarity (PILOT-1 saw 1/3 at an order-3 point)")
println("  in the echelon basis with pivots 0..14 that line is the vector with pivot n = ", resid)
# --- the SAME mechanism at k = 8 : a second, independent instance of the prediction --------
# (derived from the same spec sec.4.2 formula; written down BEFORE the k=8 basis was computed)
resid8 = mod(-div(8,2), 9)
piv8 = [nn for nn in 0:(dimSk(8)-1) if nn % 9 == resid8]
println("\n[G4'-e bis] same mechanism at k = 8 (stated before the k=8 basis run):")
println("  dim M_8(Delta(9,9,9)) = ", dimMkDelta(8), "  inside dim S_8(Gamma') = ", dimSk(8))
println("  residue n = -k/2 = ", resid8, " (mod 9) ; echelon pivots 0..", dimSk(8)-1,
        " -> the lacunary vectors must be exactly those with pivot n in ", piv8,
        " (that is ", length(piv8), " vectors, matching dim M_8(Delta) = ", dimMkDelta(8), ")")

open(joinpath(@__DIR__,"pilot2_ben2_i_rrtable_out.json"),"w") do io
    JSON3.pretty(io, Dict("schema"=>"pilot2-ben2-rrtable/v1",
      "gamma_prime_genus"=>GX, "delta_cone_orders"=>DELTA_ES, "k_list"=>ks,
      "deg_Lk_gamma_prime"=>[degLk(k,GX,Int[]) for k in ks],
      "dim_Sk_gamma_prime"=>[dimSk(k) for k in ks],
      "deg_Lk_delta"=>[degLk(k,0,DELTA_ES) for k in ks],
      "dim_Mk_delta"=>[dimMkDelta(k) for k in ks],
      "dim_M6_delta"=>k6, "G4e_predicted_residue_mod9"=>resid,
      "G4e_predicted_pivot_n"=>resid,
      "G4e_bis_k"=>8, "G4e_bis_dim_M8_delta"=>dimMkDelta(8),
      "G4e_bis_residue_mod9"=>resid8, "G4e_bis_predicted_pivots"=>piv8))
end
println("EXPORTED= scratchpad/pilot2_ben2_i_rrtable_out.json")
println("DONE")
