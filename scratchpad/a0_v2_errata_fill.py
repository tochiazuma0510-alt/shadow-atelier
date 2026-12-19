#!/usr/bin/env python3
"""a0_v2_errata_fill.py -- fill the [[SEEDCOEF]] / [[ARTIFACTS]] placeholders of the v2 errata from the machine outputs,
add the executed pivot-scan numbers of R1(b), compute the literal G-level correction word and its sha, and print the errata sha."""
import json, hashlib, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; SP = ROOT / "scratchpad"
ERR = ROOT / "sol/fable_reply_r07_a0_paper_closure_v2_errata.md"
def canon(v): return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def sha(v): return hashlib.sha256(canon(v)).hexdigest()
def sha16(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]
S = json.loads((SP / "a0_v2_seedcoef504.json").read_text())
W = json.loads((SP / "a0_v2_words.json").read_text()); rels = W["relators"]
out = (SP / "a0_v2_seedcoef504_output.txt").read_text()
def fr(w):
    o = []
    for a in w:
        if o and o[-1] == -a: o.pop()
        else: o.append(a)
    return o
def inv(w): return [-a for a in reversed(w)]
def mul(*ws):
    o = []
    for w in ws: o = fr(o + list(w))
    return o
# literal G-level correction word  prod (d r_i d^-1)^c  in the order of the term list
lit = []
for i, v, g1, d, c in S["terms"]:
    conj = mul(d, rels[i - 1], inv(d))
    for _ in range(c): lit = mul(lit, conj)
lit_sha = sha(lit)
def ex(w): return [sum(1 if a == i else -1 if a == -i else 0 for a in w) for i in (1, 2)]
e = ex(lit); assert e[0] % 18 == 0 and e[1] % 18 == 0
nu = [(e[0] // 18) % 3, (e[1] // 18) % 3]; assert nu == S["nu"]
# m1*(1,0) + m2*(2,2) = -nu  over F3
sol = [(m1, m2) for m1 in range(3) for m2 in range(3) if ((m1 + 2 * m2) % 3, (2 * m2) % 3) == ((-nu[0]) % 3, (-nu[1]) % 3)]
m1, m2 = sol[0]
rho_ok = re.search(r"rho_\*\(T_res\) == 0: (\w+)", out).group(1)
seeds_used = sorted(set(t[0] for t in S["terms"]))
rhom = json.loads((SP / "a0_v2_rhomat_pivots.json").read_text())
block = """rank of the 44 x 504 correlated rows C_i(g):        %d   (= dim A_g^G(K_G) of §4.2; %d columns, %d of them zero)
T_G in their span:                                    YES  (consistent with §4.2 and Luna 538)
seed-coefficient solution:                            %d terms c_{i,g} in {1,2}, seeds used %s
   canonical sha256 of [[i, g_index, g one-line, d_g, c]]:   %s
   literal G-level correction word  prod (d_g r_i d_g^-1)^c: length %d, canonical sha256 %s
   nu(word) = %s  ->  cancel with r_1^%d r_2^%d   (m1*(1,0) + m2*(2,2) = -nu over F_3)
canonical Q_0-lift z_0 (same words over Q_0):         A_g(z_0) nnz %s ; T_res = pi_H(T) - A_g(z_0): nnz %d
   rho_*(T_res) == 0:  %s      T_res canonical sha256 %s
   (T_res is the right-hand side of the fibre system (4.2) / of (3.4) after the shift by z_0)
files: scratchpad/a0_v2_seedcoef504.py, .._output.txt, .._json (terms, shas)""" % (
    S["rank_of_correlated_rows"], S["columns"], S["zero_columns"], len(S["terms"]), seeds_used, S["sha256"],
    len(lit), lit_sha, nu, m1, m2, re.search(r"A_g\(z_0\) nnz (\d+)", out).group(1), S["T_res_nnz"], rho_ok, S["T_res_sha256"])
desc = {"a0_v2_rungs.g": "rungs 2/3: |Q'|, Gamma_{Q'}, d_3, H_1(N;F_3)", "a0_v2_rungs_output.txt": "",
        "a0_v2_seedcoef504.py": "504 chord solution -> seed coefficients; literal word; Q_0 lift; T_res", "a0_v2_seedcoef504_output.txt": "",
        "a0_v2_seedcoef504.json": "the seed-coefficient solution (terms, shas)",
        "a0_v2_rhomat.py": "M_rho pivot-chord scan (R1(b))", "a0_v2_rhomat_output.txt": "", "a0_v2_rhomat_pivots.json": "505 pivot chords",
        "a0_v2_errata_fill.py": "this filler (literal word sha, placeholders)"}
art = "\n".join("%-30s %s   %s" % (n, sha16(SP / n), d) for n, d in desc.items() if (SP / n).exists())
s = ERR.read_text(encoding="utf-8")
assert "[[SEEDCOEF]]" in s and "[[ARTIFACTS]]" in s
s = s.replace("[[SEEDCOEF]]", block).replace("[[ARTIFACTS]]", art)
old = "Cost: 1.47·10^6 walks of ≤ 45 steps plus 1.47·10^6 products by a 505 × 505 matrix over `F_3` (seconds to minutes; **not\nexecuted here** — specification only)."
assert old in s
new = ("Cost: 1.47·10^6 walks of ≤ 45 steps plus 1.47·10^6 products by a 505 × 505 matrix over `F_3` (seconds to minutes).  "
       "**Executed part** (`scratchpad/a0_v2_rhomat.py`): scanning the Q_0-chords in BFS order, the columns of `M_ρ` reach rank 505 "
       "after %d chords (last pivot at vertex index %d), confirming surjectivity numerically; pivot chord list (505 entries "
       "`[v, g, one-line]`) canonical sha256 `%s`.  The expansion `b(ẽ)` of the remaining 1,469,160 chords is **not executed** "
       "(specification only)." % (rhom["scanned"], rhom["pivot_chords"][-1][0], sha(rhom["pivot_chords"])))
s = s.replace(old, new)
# runtime note for the 4-minute rule
old2 = "**Procedure (rung 1, executed; `scratchpad/a0_v2_seedcoef504.py`, output `a0_v2_seedcoef504_output.txt`).**"
assert old2 in s
tot = re.search(r"\[\s*([\d.]+)s\] A0V2_SEEDCOEF504_DONE", out).group(1)
new2 = old2 + ("  (Single run of %s s wall clock, within the 4-minute rule by an early stop: the elimination order — seeds ascending, "
               "g in BFS order — is fixed, and the loop stops at the first seed after which T_G lies in the span; a first full-loop "
               "version (~10 min projected) was stopped at seed 23 and replaced, its per-seed ranks (394 after seed 3, 405 after "
               "seed 20) agreeing with the early-stop run.)" % tot)
s = s.replace(old2, new2)
ERR.write_text(s, encoding="utf-8")
print(block); print("----"); print(art)
b = ERR.read_bytes(); print("ERRATA bytes", len(b), "sha256", hashlib.sha256(b).hexdigest())
