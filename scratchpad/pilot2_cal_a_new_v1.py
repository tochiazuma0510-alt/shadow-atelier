#!/usr/bin/env python3
# pilot2_cal_a_new_v1.py -- CAL-A (new) hand-check for PILOT-2 spec v1.1 (§3.4).
# Target: BelyiDB entry 5T1-[5,5,5]-5-5-5-g2  (degree 5, G = C_5, genus 2).
#
# Claim under test: the "G-cover style" rigidity argument (the one that produced the
# WRONG value Q(zeta_9)^+ in fuda-1 §1.8) predicts a degree-4 field Q(zeta_5) here,
# while the TRUE base field of all three dessins is Q -- because N_{S_5}(C_5)/C_5 = C_4
# fuses the four power-map images.  Everything below is exact integer arithmetic and
# the "true answer" is verifiable by hand (superelliptic curves y^5 = x^a (x-1)^b).

# refined passports = ordered triples of nontrivial classes of C_5 with product 1
trip = [(i, j, k) for i in range(1, 5) for j in range(1, 5) for k in range(1, 5)
        if (i + j + k) % 5 == 0]
print("refined passports (ordered class triples, all generating):", len(trip))

seen, orbits = set(), []
for t in trip:
    if t in seen:
        continue
    o = {tuple((n * a) % 5 for a in t) for n in range(1, 5)}   # power maps (Z/5)^x
    seen |= o
    orbits.append(sorted(o))

print("power-map orbit sizes:", [len(o) for o in orbits])
print("dessins (mere covers, = orbits under N/G fusion) =", len(orbits),
      " [DB records Size = 3]")
print("naive G-cover prediction = orbit length =", len(orbits[0]),
      " => field of degree 4 = Q(zeta_5)   <-- WRONG")
print("true answer: base field Q for all three, via y^5 = x^a (x-1)^b, phi = x,")
print("             representatives (a,b) =", [o[0][:2] for o in orbits])
print("discrepancy factor =", len(orbits[0]), "= |N_{S_5}(C_5)/C_5|")
print()
print("PILOT-2 analogue: discrepancy factor 3 = |N_{S_9}(PSL(2,8))/PSL(2,8)| = 1512/504")
