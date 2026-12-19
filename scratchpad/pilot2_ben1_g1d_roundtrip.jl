# PILOT-2 ben1 -- [G1'-d] GAP <-> Julia permutation round-trip.
# Julia computes a battery of products/inverses/powers in the frozen left-to-right convention
# and exports them; scratchpad/pilot2_ben1_g1d_check.g recomputes the SAME battery in GAP and
# compares entry by entry.  Guards against WDICT-5 (word <-> element convention drift).

using JSON3
const G = JSON3.read(read(joinpath(@__DIR__,"pilot2_ben1_g1_export.json"), String))
sa = Int.(G.sigma_a); sb = Int.(G.sigma_b); sc = Int.(G.sigma_c)
gg = Int.(G.g_order3); SS = Int.(G.S_order2); cc = Int.(G.conjugator_c)
cmp9(p,q) = [q[p[i]] for i in 1:9]                 # left_to_right: i^(pq) = (i^p)^q
invp(p) = (r = similar(p); for i in 1:9; r[p[i]] = i; end; r)
pw(p,k) = (q = collect(1:9); for _ in 1:k; q = cmp9(q,p); end; q)
ID = collect(1:9)

battery = Dict{String,Vector{Int}}(
  "sa_sb"        => cmp9(sa,sb),
  "sb_sa"        => cmp9(sb,sa),
  "sc_sb_sa"     => cmp9(cmp9(sc,sb),sa),          # the stored relator: must be the identity
  "sa_sb_sc"     => cmp9(cmp9(sa,sb),sc),
  "sa_inv"       => invp(sa),
  "sa_pow5"      => pw(sa,5),
  "sa_pow9"      => pw(sa,9),
  "conj_sa_by_g" => cmp9(cmp9(invp(gg),sa),gg),    # sa^gg = gg^-1 sa gg
  "conj_sc_by_S" => cmp9(cmp9(invp(SS),sc),SS),
  "conj_x_by_c"  => cmp9(cmp9(invp(cc),sc),cc),    # workshop x = lam3 = sigma_c
  "word_bAcB"    => cmp9(cmp9(cmp9(sb,invp(sa)),sc),invp(sb)),
)
println("[G1'-d] Julia side, left_to_right convention")
println("RELATOR_sc_sb_sa_IS_ID = ", battery["sc_sb_sa"] == ID)
println("sa^9 = id : ", battery["sa_pow9"] == ID)
for k in sort(collect(keys(battery))); println("JL_", k, " = ", battery[k]); end
open(joinpath(@__DIR__,"pilot2_ben1_g1d_roundtrip_out.json"),"w") do io
    JSON3.pretty(io, Dict("schema"=>"pilot2-ben1-g1d/v1", "convention"=>"left_to_right",
                          "battery"=>battery))
end
println("EXPORTED= scratchpad/pilot2_ben1_g1d_roundtrip_out.json")
println("DONE")
