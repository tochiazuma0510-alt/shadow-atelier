#!/usr/bin/env python3
# fal_p2_dbscan_v1.py -- FALSIFIER: survey of BelyiDB for calibration candidates
# for the PILOT-2 field-of-moduli method (spec v1 §3.3).
# Question: does the DB contain entries with Size >= 2 AND a computed base field
# (so that the "power-map orbit of the refined passport" prediction of the Galois
# orbit size can be tested against a KNOWN answer)?  Neither CAL-A (Size = 1,
# answer forced) nor CAL-B (trivial fusion) exercises the configuration used at
# the PILOT-2 target (Size > 1, NON-trivial fusion, predicted orbit size 1).
import os, re, json, collections
ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
DB   = os.path.join(ROOT, "scratchpad", "BelyiDB_repo", "belyi_db")
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); OUT.append(s); print(s, flush=True)

def scal(t, f, cast=int):
    m = re.search(r"s`"+f+r"\s*:=\s*([^;]*);", t)
    return None if not m else cast(m.group(1).strip().strip('"'))

rows = []
for d in sorted(os.listdir(DB), key=lambda s: (len(s), s)):
    dd = os.path.join(DB, d)
    if not os.path.isdir(dd): continue
    for fn in sorted(os.listdir(dd)):
        if not fn.endswith(".m"): continue
        t = open(os.path.join(dd, fn), encoding="utf-8", errors="replace").read()
        deg = scal(t, "BelyiDBDegree"); gen = scal(t, "BelyiDBGenus")
        siz = scal(t, "BelyiDBSize")
        has_bf = "BelyiDBBaseFieldData" in t
        nK = len(re.findall(r"K(\d+)<", t))
        rat = len(re.findall(r"RationalsAsNumberField\(\)", t))
        # non-rational number field definitions: NumberField(<poly>)
        nf = re.findall(r"NumberField\(([^\n]*)\)", t)
        nf = [s for s in nf if s.strip() != ""]
        has_map = "BelyiDBBelyiMaps" in t
        rows.append(dict(name=fn[:-2], d=deg, g=gen, size=siz, bf=has_bf,
                         nK=nK, rat=rat, nnf=len(nf), map=has_map,
                         nfsample=nf[0][:60] if nf else ""))
say("TOTAL_ENTRIES", len(rows))
say("WITH_BASE_FIELD", sum(1 for r in rows if r["bf"]))
say("WITH_BELYI_MAP", sum(1 for r in rows if r["map"]))
cand = [r for r in rows if r["bf"] and r["size"] and r["size"] >= 2]
say("WITH_BASE_FIELD_AND_SIZE>=2", len(cand))
say("  of those, degree<=9:", sum(1 for r in cand if r["d"] <= 9))
say("  of those, genus>=3 :", sum(1 for r in cand if r["g"] >= 3))
bysz = collections.Counter(r["size"] for r in cand)
say("  size distribution", dict(sorted(bysz.items())))
say("")
say("=== first 40 candidates (Size>=2 with computed base field) ===")
for r in cand[:40]:
    say("  {name:44s} d={d} g={g} size={size} nK={nK} rational_fields={rat} nonrat={nnf}".format(**r))
say("")
say("=== candidates with a NON-rational base field (real 2-sided calibration) ===")
nonrat = [r for r in cand if r["rat"] < r["nK"]]
say("count", len(nonrat))
for r in nonrat[:40]:
    say("  {name:44s} d={d} g={g} size={size} nK={nK} rat={rat}  nf: {nfsample}".format(**r))
say("")
say("=== genus >= 3 entries with a computed Belyi map (L6' calibration stock) ===")
g3 = [r for r in rows if r["g"] and r["g"] >= 3 and r["map"]]
say("count", len(g3))
for r in g3[:30]:
    say("  {name:44s} d={d} g={g} size={size}".format(**r))
say("")
say("=== genus == 4 entries in the DB at all ===")
g4 = [r for r in rows if r["g"] == 4]
say("count", len(g4), " with map:", sum(1 for r in g4 if r["map"]))
for r in g4[:20]:
    say("  {name:44s} d={d} g={g} size={size} map={map}".format(**r))

open(os.path.join(ROOT, "scratchpad", "fal_p2_dbscan_v1_out.txt"), "w",
     encoding="ascii", errors="replace").write("\n".join(OUT) + "\n")
