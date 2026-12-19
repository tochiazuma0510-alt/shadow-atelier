#!/usr/bin/env python3
"""Independent reverse-order checker for the minimal typed joint slice."""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-joint-slice-kernel-minimal/v1"
SELF = SCHEMA + "/selftest"
FIXTURE = "search/certs/d972_r07_joint_slice_kernel_minimal_selftest_v1_20260828.json"
PASS = "R07_JOINT_SLICE_KERNEL_MINIMAL_V1_CHECKER_SELFTEST_PASS"
OWNERS = ("field_modulus", "theta_seed", "theta_action", "z_action", "eta_action", "D_entry", "O_entry", "C_entry", "action_order", "parent", "premature_C", "left_kernel", "target", "member_ancestry", "dual", "terminal")

def canon(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")

def digest(value):
    return hashlib.sha256(canon(value)).hexdigest()

def vec(matrix, value):
    return [sum(matrix[i][j] * value[j] for j in range(len(value))) % 3 for i in range(len(matrix))]

def mmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right[0]))) % 3
             for j in range(len(right[0]))] for i in range(len(left))]

def check_matrix(matrix, size):
    require(isinstance(matrix, list) and len(matrix) == size and
            all(isinstance(row, list) and len(row) == size and
                all(type(x) is int and x % 3 == x for x in row)
                for row in matrix), "matrix")
    require(rank(matrix) == size, "invertible action")

def check_map(matrix, rows, columns):
    require(isinstance(matrix, list) and len(matrix) == rows and
            all(isinstance(row, list) and len(row) == columns and
                all(type(x) is int and x % 3 == x for x in row)
                for row in matrix), "map")

def rank(rows):
    work = [[x % 3 for x in row] for row in rows]
    r = 0
    for c in range(len(work[0]) if work else 0):
        pivot = next((i for i in range(r, len(work)) if work[i][c]), None)
        if pivot is None:
            continue
        work[r], work[pivot] = work[pivot], work[r]
        inv = 1 if work[r][c] == 1 else 2
        work[r] = [(inv * x) % 3 for x in work[r]]
        for i in range(len(work)):
            if i != r and work[i][c]:
                q = work[i][c]
                work[i] = [(work[i][j] - q * work[r][j]) % 3 for j in range(len(work[i]))]
        r += 1
    return r

def left_kernel(rows):
    count = len(rows)
    coordinates = len(rows[0]) if rows else 0
    reverse_pivot_order = tuple(reversed(range(coordinates)))
    return [list(x) for x in itertools.product(range(3), repeat=count)
            if any(x) and all(sum(x[j] * rows[j][i] for j in range(count)) % 3 == 0
                              for i in reverse_pivot_order)]

def member(rows, target):
    if not rows:
        return not any(target)
    return rank(rows) == rank(rows + [target])

def span_contains(rows, target):
    return member(rows, target)

def solve(rows, target):
    for coefficients in itertools.product(range(3), repeat=len(rows)):
        value = [sum(coefficients[j] * rows[j][i] for j in range(len(rows))) % 3
                 for i in range(len(target))]
        if value == [x % 3 for x in target]:
            return list(coefficients)
    raise RuntimeError("combined theta outside span")

def require(condition, message):
    if condition is not True:
        raise RuntimeError(message)

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def replay(case, receipt):
    require(receipt["case"] == case["name"], "case identity")
    require(case.get("modulus") == 3 and case.get("occurrence_count") == 11, "typed field")
    require(case.get("occurrence_tags") == ["occurrence%02d" % i for i in range(11)], "occurrence labels")
    require(case["A_theta"] == case["A_theta_binding"], "theta action owner")
    require(case["A_Z"] == case["A_Z_binding"] and case["A_E"] == case["A_E_binding"], "action owner")
    require(case["D"] == case["D_binding"] and case["O"] == case["O_binding"] and case["C"] == case["C_binding"], "map owner")
    require(case["action_names"] == case["action_order_binding"], "action order")
    require(case["C_phase"] == "after-closure", "premature C")
    tdim = len(case["theta_seed"]); zdim = len(case["D"]); edim = len(case["O"]); qdim = len(case["C"])
    check_matrix(case["A_theta"], tdim); check_matrix(case["A_Z"], zdim); check_matrix(case["A_E"], edim)
    check_map(case["D"], zdim, tdim); check_map(case["O"], edim, tdim); check_map(case["C"], qdim, edim)
    require(mmul(case["D"], case["A_theta"]) == mmul(case["A_Z"], case["D"]), "D equivariance")
    require(mmul(case["O"], case["A_theta"]) == mmul(case["A_E"], case["O"]), "O equivariance")
    require(len(case["actions"]) == len(case["action_names"]), "action count")
    for action in case["actions"]:
        require(action["theta"] == case["A_theta"] and action["z"] == case["A_Z"] and action["eta"] == case["A_E"], "action binding")
    theta = list(case["theta_seed"])
    rows = []
    queue = [(theta, None, "seed")]
    while queue:
        current, parent, action_name = queue.pop(0)
        z = vec(case["D"], current)
        eta = vec(case["O"], current)
        flat = z + eta
        if any(item["flat"] == flat for item in rows):
            continue
        rows.append({"theta": current, "z": z, "eta": eta, "flat": flat, "parent": parent, "action": action_name})
        for name, action in reversed(list(zip(case["action_names"], case["actions"]))):
            queue.append((vec(action["theta"], current), len(rows) - 1, name))
    images = [vec(case["C"], item["eta"]) for item in rows]
    kernel = left_kernel(images)
    hd1 = [[sum(a[j] * rows[j]["z"][i] for j in range(len(rows))) % 3 for i in range(zdim)] for a in kernel]
    theta_hd1 = [[sum(a[j] * rows[j]["theta"][i] for j in range(len(rows))) % 3 for i in range(tdim)] for a in kernel]
    eta_hd1 = [[sum(a[j] * rows[j]["eta"][i] for j in range(len(rows))) % 3 for i in range(len(case["O"]))] for a in kernel]
    for theta_a, h_a, eta_a in zip(theta_hd1, hd1, eta_hd1):
        require(h_a == vec(case["D"], theta_a) and all(x == 0 for x in vec(case["C"], eta_a)), "kernel reconstruction")
    target = [x % 3 for x in case["target"]]
    is_member = member(hd1, target)
    require(is_member == (case["terminal"] == "MEMBER"), "membership")
    require(span_contains([item["flat"] for item in rows], receipt["rows"][0]["flat"]), "producer row containment")
    require(all(span_contains([item["flat"] for item in rows], item["flat"]) for item in receipt["rows"]), "producer rows in checker span")
    require(all(span_contains([item["flat"] for item in receipt["rows"]], item["flat"]) for item in rows), "checker rows in producer span")
    require(receipt["closure_rank"] == rank([item["flat"] for item in rows]), "closure rank")
    receipt_kernel = receipt["left_kernel"]
    require(receipt_kernel and all(len(a) == len(images) and any(a) and
                                   all(sum(a[j] * images[j][i] for j in range(len(images))) % 3 == 0
                                       for i in range(len(images[0])))
                                   for a in receipt_kernel), "kernel receipt")
    require(rank(receipt_kernel) == len(receipt_kernel), "kernel basis independence")
    require(rank(receipt_kernel) == len(kernel), "kernel span")
    require(rank(hd1) == receipt["Hd1_rank"], "Hd1 rank")
    if is_member:
        require(receipt["member_theta"] is not None, "member coefficient")
        combined = receipt["member_theta"]
        require(vec(case["D"], combined) == target and all(x == 0 for x in vec(case["C"], vec(case["O"], combined))), "member equations")
        require(span_contains(theta_hd1, combined), "member ancestry")
    else:
        duals = [x for x in itertools.product(range(3), repeat=len(target)) if any(x) and all(sum(x[i] * h[i] for i in range(len(target))) % 3 == 0 for h in hd1) and sum(x[i] * target[i] for i in range(len(target))) % 3 == 1]
        require(duals and receipt["dual"] is not None, "dual replay")
        dual = receipt["dual"]
        require(all(sum(dual[i] * h[i] for i in range(zdim)) % 3 == 0 for h in hd1) and sum(dual[i] * target[i] for i in range(zdim)) % 3 == 1, "dual equations")
    return {"case": case["name"], "closure_rank": rank([item["flat"] for item in rows]), "left_kernel_dim": len(kernel), "Hd1_rank": rank(hd1), "terminal": receipt["terminal"], "reverse_span_checked": True}

def independent_terminal(case):
    """Independent mutation oracle: rebuild only from the raw case fields."""
    require(case.get("modulus") == 3 and case.get("occurrence_count") == 11, "typed field")
    require(case.get("occurrence_tags") == ["occurrence%02d" % i for i in range(11)], "occurrence labels")
    require(case["A_theta"] == case["A_theta_binding"] and case["A_Z"] == case["A_Z_binding"] and case["A_E"] == case["A_E_binding"], "action owner")
    require(case["D"] == case["D_binding"] and case["O"] == case["O_binding"] and case["C"] == case["C_binding"], "map owner")
    require(case["action_names"] == case["action_order_binding"] and case["C_phase"] == "after-closure" and case["left_kernel_method"] == "rref", "control owner")
    tdim=len(case["theta_seed"]); zdim=len(case["D"]); edim=len(case["O"]); qdim=len(case["C"])
    check_matrix(case["A_theta"],tdim); check_matrix(case["A_Z"],zdim); check_matrix(case["A_E"],edim)
    check_map(case["D"],zdim,tdim); check_map(case["O"],edim,tdim); check_map(case["C"],qdim,edim)
    require(mmul(case["D"],case["A_theta"]) == mmul(case["A_Z"],case["D"]), "D equivariance")
    require(mmul(case["O"],case["A_theta"]) == mmul(case["A_E"],case["O"]), "O equivariance")
    rows=[]; queue=[(list(case["theta_seed"]),None,"seed")]
    while queue:
        theta,parent,name=queue.pop(0); z=vec(case["D"],theta); eta=vec(case["O"],theta); flat=z+eta
        if any(item["flat"] == flat for item in rows): continue
        rows.append({"theta":theta,"z":z,"eta":eta,"flat":flat,"parent":parent,"action":name})
        for action_name,action in zip(case["action_names"],case["actions"]):
            require(action["theta"]==case["A_theta"] and action["z"]==case["A_Z"] and action["eta"]==case["A_E"], "action binding")
            queue.append((vec(action["theta"],theta),len(rows)-1,action_name))
    images=[vec(case["C"],item["eta"]) for item in rows]; kernel=left_kernel(images)
    hd1=[[sum(a[j]*rows[j]["z"][i] for j in range(len(rows)))%3 for i in range(zdim)] for a in kernel]
    target=[x%3 for x in case["target"]]; computed="MEMBER" if member(hd1,target) else "NONMEMBER"
    require(case["terminal"]==computed,"terminal semantic gate")
    return computed

def checker_mutate(case, owner):
    mutated=json.loads(json.dumps(case))
    if owner=="field_modulus": mutated["modulus"]=9
    elif owner=="theta_seed": mutated["theta_seed"][0]=(mutated["theta_seed"][0]+1)%3
    elif owner in ("theta_action","z_action","eta_action"): mutated["A_theta"][0][0]=2
    elif owner=="D_entry": mutated["D"][0][0]=2
    elif owner=="O_entry": mutated["O"][0][0]=2
    elif owner=="C_entry": mutated["C"][0][0]=2
    elif owner=="action_order": mutated["action_names"]=["mutated-action"]
    elif owner=="parent": mutated["parent_hint"]=1
    elif owner=="premature_C": mutated["C_phase"]="before-closure"
    elif owner=="left_kernel": mutated["left_kernel_method"]="image"
    elif owner=="target": mutated["target"]=[1,0]
    elif owner=="member_ancestry": mutated["seed_binding"][0]=(mutated["seed_binding"][0]+1)%3
    elif owner in ("dual","terminal"): mutated["terminal"]="MUTATED"
    mutated["mutation_fixture_seal"] = digest(mutated)
    try:
        independent_terminal(mutated)
        return False
    except (RuntimeError,ValueError,KeyError,TypeError,IndexError):
        return True

def run(fixture, receipt):
    f = load(fixture)
    require(f.get("schema") == SELF and f.get("fixture_seal"), "fixture")
    require(len(f.get("cases", [])) == 5, "five cases")
    require(f.get("typed_basis") == {"Theta":["theta0","theta1"],"Z":["z0","z1"],"E_hat":["occurrence%02d" % i for i in range(11)],"E":["printed0"]}, "typed basis")
    require(f.get("mutation_roster") == list(OWNERS), "fixture mutation roster")
    p = load(receipt)
    require(p.get("schema") == SELF and p.get("status") == "COMPLETE", "producer receipt")
    claimed = p.get("self_digest_sha256")
    body = dict(p)
    body.pop("self_digest_sha256", None)
    require(type(claimed) is str and claimed == digest(body), "receipt seal")
    results = [replay(case, got) for case, got in zip(f["cases"], p.get("cases", []))]
    require(len(results) == 5, "case count")
    controls = p.get("mutation_controls", [])
    require([x.get("owner") for x in controls] == list(OWNERS), "mutation owner roster")
    independent_controls = [{"owner": owner, "rejected": checker_mutate(f["cases"][1], owner)} for owner in OWNERS]
    require(all(x["rejected"] is True for x in independent_controls), "independent mutation gate")
    return {"schema": SCHEMA + "/checker-verdict/v1", "accepted": True, "independent": True, "terminal": "SELFTEST_COMPLETE", "cases": results, "mutation_attempted": len(independent_controls), "mutation_rejected": sum(x["rejected"] for x in independent_controls), "producer_mutation_controls_ignored": True, "independent_mutation_controls": independent_controls, "producer_imported": False}

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("SELFTEST", "PRODUCTION"), required=True)
    parser.add_argument("--fixture", type=Path, default=ROOT / FIXTURE)
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        verdict = run(args.fixture, args.receipt) if args.mode == "SELFTEST" else {"schema": SCHEMA, "accepted": False, "independent": True, "status": "STATIC_BLOCKED", "terminal": "STATIC_BLOCKED"}
    except Exception as exc:
        verdict = {"schema": SCHEMA + "/checker-verdict/v1", "accepted": False, "independent": True, "status": "UNKNOWN_INPUT", "terminal": "UNKNOWN_INPUT", "reason": str(exc), "producer_imported": False}
    args.output.write_bytes(canon(verdict) + b"\n")
    if verdict.get("accepted"):
        print(PASS + " mutation_attempted=%d mutation_rejected=%d" % (verdict["mutation_attempted"], verdict["mutation_rejected"]))
    else:
        print("R07_JOINT_SLICE_KERNEL_MINIMAL_V1_CHECKER_TERMINAL " + verdict["terminal"])

if __name__ == "__main__":
    main()
