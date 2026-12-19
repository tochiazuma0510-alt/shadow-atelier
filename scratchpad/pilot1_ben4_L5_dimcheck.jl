# PILOT-1 ben4 -- external validation of the weight-k dimension formula used in stage 2,
# against the three published examples in Voight-Willis (arXiv:1205.0045) Section 4, and
# the resulting table for our target's orbifold signature (0;7,7,2).
dimMk(k,gp,es) = k==0 ? 1 : k==2 ? gp : (k-1)*(gp-1) + sum(div(k*(e-1), 2*e) for e in es)
degDk(k,gp,es) = div(k,2)*(2gp-2) + sum(div(k*(e-1), 2*e) for e in es)

println("EXTERNAL VALIDATION against Voight-Willis published examples:")
println("  VW Ex.2, sig (0;2,2,3,3), k=4 : formula=", dimMk(4,0,[2,2,3,3]), "   VW p.20: \"this space has dimension 1\"")
println("  VW Ex.3, sig (1;2,2),     k=2 : formula=", dimMk(2,1,[2,2]),     "   VW p.22: \"S_2(Gamma) is 1-dimensional\"")
println("  VW Ex.4, sig (2;-),       k=2 : formula=", dimMk(2,2,Int[]),     "   VW p.26: \"S_2(Gamma) is 2-dimensional\"")
println("\nTARGET Gamma, signature (0;7,7,2):")
for k in 2:2:20
    println("  k=", lpad(k,2), "  dim M_k = ", dimMk(k,0,[7,7,2]),
            "   deg D_k = ", k==2 ? "n/a" : string(degDk(k,0,[7,7,2])))
end
println("\nben3 cert claimed dim S_4=1, S_6=1, S_8=2; formula (ben3's own quoted KMSV (5.4)) gives:")
for k in (4,6,8); println("  k=", k, " -> ", dimMk(k,0,[7,7,2])); end
println("\nDelta(7,2,3), signature (0;7,2,3): dim M_12(Delta) = ", dimMk(12,0,[7,2,3]))
