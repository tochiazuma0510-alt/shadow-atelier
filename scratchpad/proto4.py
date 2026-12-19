import importlib.util, json, os

HERE = "C:/Users/81905/Desktop/shadow-atelier/search"
spec = importlib.util.spec_from_file_location("nn", os.path.join(HERE, "ninfty-checker-native.py"))
nn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nn)

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

for fname in ["checker_pos_01.json", "checker_pos_02.json", "checker_pos_03.json"]:
    cand = load(os.path.join(HERE, "fixtures/ninfty", fname))
    res = nn.construct_checker_native(cand["a"], cand["p"], cand["f6"])
    if res["status"] != "ok":
        print(fname, "STATUS:", res["status"], res.get("diagnostics"))
        continue
    total = sum(e["multiplicity"] for e in res["ramification_divisor_on_C"])
    print(fname, "status=ok total_mult=", total, "matches_Or=", res["orientation_derivation"]["matches_Or_hypothesis"])

# degenerate: beta candidate (fails T1, gcd degree 1)
beta = load("C:/Users/81905/Desktop/shadow-atelier/search/certs/ep_first_run/beta_candidate.json")
res = nn.construct_checker_native(beta["a"], beta["p"], beta["f6"])
print("beta:", res["status"], res.get("diagnostics"))

# degenerate: bad degrees
res2 = nn.construct_checker_native(["1","1"], ["1","1"], ["1","1","1"])
print("bad-degree:", res2["status"], res2.get("diagnostics"))
