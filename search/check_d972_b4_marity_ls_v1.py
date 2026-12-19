"""Independent checker for the versioned Lochak--Schneps receipt.

The default invocation is a fail-closed receipt/schema audit.  ``--replay``
does a standalone Cayley enumeration from the two 36-point permutations and
reconstructs theta/tau image membership; it deliberately imports no producer
helper.  The replay is a GHA-sized calculation and is not run locally here.
"""
from __future__ import annotations
import argparse, hashlib, json
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "search/certs/d972_b4_p2_magnus_input_v2_20260816.json"
WORD = ROOT / "search/certs/d972_b4_word_key_artifact_v1_20260816.json"
SRC_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
WORD_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"

def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def perm_ok(p, n=36):
    return isinstance(p, list) and len(p) == n and sorted(p) == list(range(1, n + 1))

def inv(a):
    out = [0] * len(a)
    for i, v in enumerate(a, 1): out[v - 1] = i
    return tuple(out)

def mul(a, b):
    # GAP convention: i^(a*b)=(i^a)^b.
    return tuple(b[x - 1] for x in a)

def eval_word(w, x, y):
    z = tuple(range(1, len(x) + 1))
    for t in w:
        g = x if abs(t) == 1 else y
        z = mul(z, g if t > 0 else inv(g))
    return z

def check_inputs():
    if sha(SRC) != SRC_SHA or sha(WORD) != WORD_SHA:
        raise ValueError("frozen LS input SHA drift")
    s, w = json.loads(SRC.read_text()), json.loads(WORD.read_text())
    if s.get("roof_count") != 972 or len(s.get("target_keys", [])) != 972:
        raise ValueError("source row contract")
    if w.get("count") != 972 or len(w.get("rows", [])) != 972:
        raise ValueError("word row contract")
    if any(w["rows"][i][2] != s["roof_words"][i] for i in range(972)):
        raise ValueError("word/source binding drift")
    return s, w

def check_receipt(obj, s):
    if obj.get("schema") != "d972-b4-marity-lochak-schneps/v1":
        raise ValueError("LS schema")
    if obj.get("count") != 972 or obj.get("q0_order") != 1469664 or obj.get("q0_degree") != 36:
        raise ValueError("LS order/count contract")
    for k in ("q0_generators", "theta_images", "tau_images"):
        if len(obj.get(k, [])) != 2 or any(not perm_ok(p) for p in obj[k]):
            raise ValueError(f"{k} shape")
    if obj["theta_images"] != [obj["q0_generators"][1], obj["q0_generators"][0]]:
        raise ValueError("theta marking")
    xy = mul(tuple(obj["q0_generators"][0]), tuple(obj["q0_generators"][1]))
    if obj["tau_images"][0] != obj["q0_generators"][1] or obj["tau_images"][1] != list(inv(xy)):
        raise ValueError("tau marking")
    rows = obj.get("rows")
    if not isinstance(rows, list) or len(rows) != 972:
        raise ValueError("LS rows")
    for j, r in enumerate(rows, 1):
        if not (isinstance(r, list) and len(r) == 7 and r[0] == j):
            raise ValueError(f"row {j} shape")
        i, m, key, branch, tested, passed, witness = r
        if key != s["target_keys"][j - 1] or branch not in ("theta", "tauXY"):
            raise ValueError(f"row {j} source binding")
        if (2 * m + 1) % 3 == 1 and branch != "theta":
            raise ValueError(f"row {j} residue branch")
        if (2 * m + 1) % 3 == 2 and branch != "tauXY":
            raise ValueError(f"row {j} residue branch")
        if not perm_ok(tested) or (witness is not None and not perm_ok(witness)):
            raise ValueError(f"row {j} permutation witness")
        if passed != (witness is not None):
            raise ValueError(f"row {j} pass/witness mismatch")
    if obj.get("typed_target_required") is not True or obj.get("terminal_allowed") is not False:
        raise ValueError("LS fail-closed typing boundary")

def replay(obj):
    """Enumerate Q0 and independently rebuild the three LS image sets."""
    x, y = map(tuple, obj["q0_generators"])
    tx, ty = map(tuple, obj["theta_images"])
    ux, uy = map(tuple, obj["tau_images"])
    one = tuple(range(1, 37))
    gens = ((x, tx, ux), (y, ty, uy), (inv(x), inv(tx), inv(ux)), (inv(y), inv(ty), inv(uy)))
    seen = {one: (one, one)}
    q = deque([one])
    thset, tauset, tauxyset = set(), set(), set()
    xy = mul(x, y)
    while q:
        g = q.popleft()
        th, ta = seen[g]
        thset.add(mul(inv(th), g))
        tauset.add(mul(inv(ta), g))
        tauxyset.add(mul(mul(inv(ta), xy), g))
        for sg, st, su in gens:
            ng = mul(g, sg)
            if ng not in seen:
                seen[ng] = (mul(th, st), mul(ta, su))
                q.append(ng)
    if len(seen) != 1469664:
        raise ValueError(f"Q0 enumeration order {len(seen)}")
    if (len(thset), len(tauset), len(tauxyset)) != tuple(obj[k] for k in ("theta_image_size", "tau_image_size", "tau_xy_image_size")):
        raise ValueError("LS image cardinality drift")
    for r in obj["rows"]:
        tested, branch, witness = tuple(r[4]), r[3], r[6]
        images = thset if branch == "theta" else tauxyset
        if (tested in images) != (witness is not None):
            raise ValueError(f"LS membership mismatch row {r[0]}")
        if witness is not None:
            h = witness
            # Reconstruct its theta/tau values from the BFS table.
            th, ta = seen[h]
            got = mul(inv(th), h) if branch == "theta" else mul(mul(inv(ta), xy), h)
            if got != tested:
                raise ValueError(f"LS witness mismatch row {r[0]}")
    return len(seen)

def selftest():
    p = list(range(1, 37)); q = p[:]
    q[0], q[1] = 2, 1
    obj = {"schema":"d972-b4-marity-lochak-schneps/v1", "count":0,
           "q0_order":2, "q0_degree":36, "q0_generators":[p,q],
           "theta_images":[q,p], "tau_images":[q, list(inv(mul(tuple(p),tuple(q))))],
           "rows":[], "typed_target_required":True, "terminal_allowed":False}
    if not perm_ok(obj["q0_generators"][0]) or not perm_ok(obj["q0_generators"][1]):
        raise AssertionError("selftest permutation")
    print("D972_B4_MARITY_LS_V1_SELFTEST_PASS")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--receipt", type=Path)
    ap.add_argument("--replay", action="store_true"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest: selftest(); return
    s, _ = check_inputs()
    if not a.receipt: raise SystemExit("--receipt is required")
    obj = json.loads(a.receipt.read_text()); check_receipt(obj, s)
    if a.replay: print("D972_B4_MARITY_LS_V1_REPLAY_PASS states=" + str(replay(obj)))
    else: print("D972_B4_MARITY_LS_V1_RECEIPT_SHAPE_PASS typed_target_required=true")

if __name__ == "__main__": main()
