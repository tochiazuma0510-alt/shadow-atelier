"""PILOT-2 ben6 [G6'-c] part 1 (group side, elastic-generator method, R-1 compliant)
   + MU-P'' (member #4/#5/#6)  + MU-P''' (member #1)  + MU-R' (old Relabel-conjugator regression).

Conventions (spec sec.1.1): permutations act on the RIGHT, composition LEFT-TO-RIGHT:
    (a*b)(i) = b(a(i))    ;   x^g = g^{-1} * x * g
Machine output only.  No hand-copied values: the passport is re-read from the ben1 parse JSON.
"""
import json, sys, itertools, hashlib, os

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ROOT)

N = 9
ID = tuple(range(N))

def comp(a, b):          # (a*b)(i) = b(a(i))
    return tuple(b[a[i]] for i in range(N))

def inv(a):
    r = [0]*N
    for i in range(N):
        r[a[i]] = i
    return tuple(r)

def conj(x, g):          # x^g = g^{-1} x g
    return comp(comp(inv(g), x), g)

def order(a):
    o, c = 1, a
    while c != ID:
        c = comp(c, a); o += 1
    return o

def ctype(a):
    seen = [False]*N; out = []
    for i in range(N):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]:
                seen[j] = True; j = a[j]; l += 1
            out.append(l)
    return tuple(sorted(out))

def nfix(a):
    return sum(1 for i in range(N) if a[i] == i)

def gen_group(gens):
    frontier = [ID]; S = {ID}
    while frontier:
        nf = []
        for h in frontier:
            for g in gens:
                k = comp(h, g)
                if k not in S:
                    S.add(k); nf.append(k)
        frontier = nf
    return S

def perm_str(a):
    seen=[False]*N; parts=[]
    for i in range(N):
        if not seen[i] and a[i]!=i:
            cyc=[]; j=i
            while not seen[j]:
                seen[j]=True; cyc.append(j+1); j=a[j]
            parts.append("("+",".join(map(str,cyc))+")")
        seen[i]=True
    return "".join(parts) if parts else "()"

# ---------------------------------------------------------------- input
src = os.path.join(REPO, "scratchpad", "pilot2_s1_parse_out.json")
P = json.load(open(src))
PASS = P["passport_triples"]                    # stored order (lam1,lam2,lam3), lam3*lam2*lam1=id
assert len(PASS) == 6

def workshop(member):                            # member is 1-based; workshop order x*y*z = id
    l1, l2, l3 = PASS[member-1]
    t = tuple(tuple(v-1 for v in p) for p in (l3, l2, l1))
    assert comp(comp(t[0], t[1]), t[2]) == ID, "workshop relator xyz=id failed"
    return t

# ---------------------------------------------------------------- solvers
def solve_order3(x, y, z, exhaustive=False):
    """all g in S_9 with x^g=y, y^g=z, z^g=x.  Returns list."""
    sols = []
    if exhaustive:
        for p in itertools.permutations(range(N)):
            if conj(x, p) == y and conj(y, p) == z and conj(z, p) == x:
                sols.append(p)
        return sols
    # coset method: solutions of x^g=y form a coset C(x)*g0 (if nonempty)
    g0 = match_conj(x, y)
    if g0 is None:
        return []
    for c in cyclic_centraliser(x):
        g = comp(c, g0)
        if conj(x, g) == y and conj(y, g) == z and conj(z, g) == x:
            sols.append(g)
    return sols

def solve_transposition(x, y, z, exhaustive=False):
    """all S in S_9 with x^S=y, y^S=x  (z's branch point fixed)."""
    sols = []
    if exhaustive:
        for p in itertools.permutations(range(N)):
            if conj(x, p) == y and conj(y, p) == x:
                sols.append(p)
        return sols
    g0 = match_conj(x, y)
    if g0 is None:
        return []
    for c in cyclic_centraliser(x):
        g = comp(c, g0)
        if conj(x, g) == y and conj(y, g) == x:
            sols.append(g)
    return sols

def cyclic_centraliser(x):
    """C_{S_9}(x) for x a 9-cycle = <x> (order 9).  Verified by construction below."""
    out = []; c = ID
    for _ in range(order(x)):
        out.append(c); c = comp(c, x)
    return out

def match_conj(x, y):
    """one g with x^g = y, for x,y single 9-cycles: map the cycle of x onto the cycle of y."""
    if ctype(x) != ctype(y):
        return None
    # x is a 9-cycle: orbit 0 -> x(0) -> ...  ; y likewise from 0
    ox = [0]
    while len(ox) < N:
        ox.append(x[ox[-1]])
    oy = [0]
    while len(oy) < N:
        oy.append(y[oy[-1]])
    g = [0]*N
    for k in range(N):
        g[ox[k]] = oy[k]
    g = tuple(g)
    return g if conj(x, g) == y else None

def relabel(t, rho):
    """Relabel(t,rho) = (t_{rho(0)}, t_{rho(1)}, (t_{rho(0)} t_{rho(1)})^{-1})  -- the FORBIDDEN method"""
    a, b = t[rho[0]], t[rho[1]]
    return (a, b, inv(comp(a, b)))

def simult_conjugator(t, s):
    """all c with t_j^c = s_j for j=0,1,2 (exhaustive over the coset of C(t_0))."""
    out = []
    g0 = match_conj(t[0], s[0])
    if g0 is None:
        return []
    for c0 in cyclic_centraliser(t[0]):
        c = comp(c0, g0)
        if all(conj(t[j], c) == s[j] for j in range(3)):
            out.append(c)
    return out

# ---------------------------------------------------------------- analysis per member
def analyse(member, exhaustive=False):
    x, y, z = workshop(member)
    G = gen_group([x, y])
    rec = {"member": member,
           "x": [v+1 for v in x], "y": [v+1 for v in y], "z": [v+1 for v in z],
           "G_order": len(G),
           "three_components_G_conjugate": all(
               any(conj(x, g) == w for g in G) for w in (y, z)),
           }
    # centraliser of x in S_9 is <x> : verify (needed for the coset method to be exhaustive)
    cx = [p for p in itertools.permutations(range(N)) if conj(x, p) == x] if exhaustive else None
    if cx is not None:
        rec["centraliser_of_x_in_S9_order"] = len(cx)
        rec["centraliser_of_x_equals_cyclic"] = (set(cx) == set(cyclic_centraliser(x)))

    s3 = solve_order3(x, y, z, exhaustive)
    rec["order3_solution_count"] = len(s3)
    if s3:
        g = s3[0]
        rec["g"] = perm_str(g); rec["g_order"] = order(g); rec["g_ctype"] = list(ctype(g))
        rec["g_cubed_is_id"] = (comp(comp(g, g), g) == ID)
        rec["g_in_G"] = (g in G)
        pu, pv, pw = inv(g), comp(g, inv(x)), x
        rec["pi_u"] = perm_str(pu); rec["pi_v"] = perm_str(pv); rec["pi_w"] = perm_str(pw)
        rec["pi_u_order"] = order(pu); rec["pi_v_order"] = order(pv); rec["pi_w_order"] = order(pw)
        rec["pi_relator_uvw_is_id"] = (comp(comp(pu, pv), pw) == ID)
        rec["pi_generates_order"] = len(gen_group([pu, pv]))
        rec["F3"] = nfix(pu) + nfix(pv)
        rec["fix_pi_u"] = nfix(pu); rec["fix_pi_v"] = nfix(pv)
        # Riemann-Hurwitz for X -> X/C_3 :  2*4-2 = 3(2g'-2) + 2*F3
        num = 6 - 2*rec["F3"]
        rec["genus_X_mod_C3"] = (num/3 + 2)/2 if num % 3 == 0 else None
        rec["C3_unramified"] = (rec["F3"] == 0)
    # involutions: three transposition equations
    invols = []
    for tag, (p, q, r) in {"fix_z": (x, y, z), "fix_y": (x, z, y), "fix_x": (y, z, x)}.items():
        sols = solve_transposition(p, q, r, exhaustive)
        d = {"tag": tag, "count": len(sols)}
        if sols:
            S = sols[0]
            d.update({"S": perm_str(S), "order": order(S), "ctype": list(ctype(S)),
                      "S_squared_is_id": comp(S, S) == ID, "fix": nfix(S),
                      "Ftau": nfix(S) + 1, "S_in_G": S in G})
            # automatic relation  r^S = r^p   (spec sec.3.5 derivation 2)
            d["third_component_conjugated_correctly"] = (conj(r, S) == conj(r, p))
            num = 6 - d["Ftau"]
            d["genus_X_mod_C2"] = (num/2 + 2)/2 if num % 2 == 0 else None
        invols.append(d)
    rec["involutions"] = invols
    rec["n_involutions"] = sum(1 for d in invols if d["count"] > 0)
    # full S_3 ?
    if s3 and rec["n_involutions"] == 3:
        S = None
        for d in invols:
            if d["count"] > 0:
                S = [w for w in solve_transposition(x, y, z, exhaustive)]
                break
        Ssol = solve_transposition(x, y, z, exhaustive)
        if Ssol:
            H = gen_group([s3[0], Ssol[0]])
            rec["group_generated_by_g_and_S_order"] = len(H)
            rec["is_S3"] = (len(H) == 6)
            rec["S_inverts_g"] = (conj(s3[0], Ssol[0]) == inv(s3[0]))
    return rec

out = {"schema": "pilot2-ben6-a-group/v1",
       "source": {"path": "scratchpad/pilot2_s1_parse_out.json",
                  "source_sha256_of_db": P["source_sha256"]},
       "convention": "left-to-right composition (a*b)(i)=b(a(i)); x^g = g^{-1} x g"}

# target member #2: EXHAUSTIVE S_9 scan (362880) as the primary, independent of the coset shortcut
tgt_ex = analyse(2, exhaustive=True)
tgt_fast = analyse(2, exhaustive=False)
out["G6c_group_side_member2_exhaustive"] = tgt_ex
out["G6c_group_side_member2_coset_method"] = tgt_fast
out["G6c_two_methods_agree"] = (
    tgt_ex["order3_solution_count"] == tgt_fast["order3_solution_count"]
    and tgt_ex.get("g") == tgt_fast.get("g")
    and [d["count"] for d in tgt_ex["involutions"]] == [d["count"] for d in tgt_fast["involutions"]]
    and [d.get("S") for d in tgt_ex["involutions"]] == [d.get("S") for d in tgt_fast["involutions"]])

# all six members (coset method; exhaustive for #1 and #4 as the two controls)
out["member_table"] = [analyse(m, exhaustive=(m in (1, 4))) for m in range(1, 7)]

# ---------------------------------------------------------------- MU-R' regression
t2 = workshop(2)
murp = []
for rho in itertools.permutations(range(3)):
    s = relabel(t2, rho)
    cs = simult_conjugator(t2, s)
    d = {"rho": list(rho), "conjugator_count": len(cs)}
    if cs:
        c = cs[0]
        d.update({"order": order(c), "ctype": list(ctype(c)), "c": perm_str(c)})
    murp.append(d)
out["MU_R_prime_relabel_conjugators"] = murp
out["MU_R_prime_orders"] = [d.get("order") for d in murp]
out["MU_R_prime_shows_order9_defect"] = any(d.get("order") == 9 for d in murp)
out["MU_R_prime_n_order9"] = sum(1 for d in murp if d.get("order") == 9)
out["MU_R_prime_note"] = ("order 9 is geometrically impossible: h_tau^2 in Aut(phi)=C_{S_9}(G)=1 "
                          "forces h_tau^2=1.  The elastic-generator method returns order 2 for the "
                          "same two relabellings.")

path = os.path.join(REPO, "scratchpad", "pilot2_ben6_a_group_out.json")
json.dump(out, open(path, "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "member_table"}, indent=1)[:6000])
print("--- member table ---")
for r in out["member_table"]:
    print(r["member"], "ord3sols", r["order3_solution_count"], "gctype", r.get("g_ctype"),
          "g_in_G", r.get("g_in_G"), "F3", r.get("F3"), "g(X/C3)", r.get("genus_X_mod_C3"),
          "n_inv", r["n_involutions"],
          "Ftau", [d.get("Ftau") for d in r["involutions"]],
          "g(X/C2)", [d.get("genus_X_mod_C2") for d in r["involutions"]],
          "S3order", r.get("group_generated_by_g_and_S_order"))
print("WROTE", path)
