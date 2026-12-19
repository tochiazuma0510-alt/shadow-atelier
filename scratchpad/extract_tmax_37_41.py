import json

def sixdelta(n):
    table = {0:0,1:5,2:7,3:9,4:4,5:9,6:11,7:13,8:8,9:13,10:15,11:17}
    return table[n % 12]

def tmax_budget(ell, tmax_theory):
    best = -1
    for t in range(0, tmax_theory + 1):
        n = ell + t
        if 5*t <= ell + 6 - sixdelta(n):
            best = t
    return best

files = [
  "scratchpad/mine_dl/tmax-scan-37-41-20260801/mine-run-tmax-scan-37-41-20260801-ell37/mine/out/tmax-scan-37-41-20260801/ell37/tmax_scan_37_ell37_20260731.json",
  "scratchpad/mine_dl/tmax-scan-37-41-20260801/mine-run-tmax-scan-37-41-20260801-ell41/mine/out/tmax-scan-37-41-20260801/ell41/tmax_scan_41_ell41_20260731.json",
]

out = []
for fn in files:
    d = json.load(open(fn, encoding="utf-8"))
    out.append(f"=== file {fn} ===")
    out.append(f"schema={d['schema']} total_time_cap_hit={d['total_time_cap_hit']}")
    for er in d["records"]:
        ell = er["ell"]
        tmax_theory = int(er["t_range"].split("..")[1])
        out.append(f"-- ell={ell} tmax_theory={tmax_theory} ell_time_cap_hit={er['ell_time_cap_hit']} n_t_records={len(er['t_records'])}")
        first_budget_fail = None
        hits = []
        for tr in er["t_records"]:
            stage = tr["stage"]
            if stage == "BUDGET_FAIL" and first_budget_fail is None:
                first_budget_fail = tr["t"]
            if stage == "HIT":
                hits.append(tr)
            out.append(f"   t={tr['t']} n={tr['n']} stage={stage}")
        predicted_tmax = tmax_budget(ell, tmax_theory)
        out.append(f"   [fact] closed-form predicted t_max_budget({ell}) = {predicted_tmax}")
        out.append(f"   [fact] first observed BUDGET_FAIL at t = {first_budget_fail}")
        for h in hits:
            cw = h["centralizer_w0"]
            out.append(f"   [HIT] t={h['t']} n={h['n']} k={h['k']} j={h['j']} gen={h['gen_label']} braid_holds={h['braid_holds']} centralizer={cw}")

text = "\n".join(out)
print(text)
with open("scratchpad/tmax_37_41_extract.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
