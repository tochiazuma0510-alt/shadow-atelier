# PILOT-1 ben2 -- G1-d closed-loop round trip: GAP -> JSON -> Julia -> compose -> JSON -> GAP -> compare.
using JSON3
g1json = JSON3.read(read("scratchpad/pilot1_g1_export.json", String))
lam1 = Int.(g1json.lam1); lam2 = Int.(g1json.lam2); lam3 = Int.(g1json.lam3)

# Julia-side composition, matching the frozen convention perm_compose=left_to_right (i^(ab)=(i^a)^b)
function compose_ltr(p,q)  # result r with r[i] = q[p[i]]  (apply p first, then q -- i^(pq)=(i^p)^q)
    return [q[p[i]] for i in 1:length(p)]
end

prod_julia = compose_ltr(compose_ltr(lam3,lam2),lam1)  # sigma_inf * sigma_1 * sigma_0 under left_to_right: apply sigma_inf first? need i^(sinf*s1*s0)=((i^sinf)^s1)^s0
println("Julia-computed sigma_inf * sigma_1 * sigma_0 (left_to_right, applying sigma_inf then sigma_1 then sigma_0) = ", prod_julia)
is_id = all(prod_julia[i]==i for i in 1:9)
println("is identity ? ", is_id)

open("scratchpad/pilot1_ben2_g1d_export.json","w") do io
    write(io, JSON3.write((prod_julia=prod_julia, lam1=lam1, lam2=lam2, lam3=lam3)))
end
println("exported: scratchpad/pilot1_ben2_g1d_export.json")
println("DONE")
