import json
import time

ords = {"1152_154161": [1,3,3,6,2,6], "1152_154163": [1,3,3,6,2,6]}

raw = {
    "1152_154161": {
        "C6": [
            {"idx":1,"m":0,"u":1,"support":0,"f":[0,0,0],"w":[0,0,0]},
            {"idx":2,"m":0,"u":1,"support":0,"f":[-2,2,0],"w":[0,0,0]},
            {"idx":3,"m":0,"u":1,"support":0,"f":[2,-2,0],"w":[0,0,0]},
            {"idx":4,"m":0,"u":1,"support":7,"f":[-6,-6,0],"w":[8,-8,-4]},
            {"idx":5,"m":0,"u":1,"support":21,"f":[-14,-4,0],"w":[-30,24,-8]},
            {"idx":6,"m":0,"u":1,"support":8,"f":[-6,-6,0],"w":[8,-8,-8]},
        ],
        "m6": [
            {"idx":1,"m":6,"u":13,"support":33,"f":[0,0,0],"w":[-44,-4,0],"xyword":"x*y*x^-1*y^-1"},
            {"idx":2,"m":6,"u":13,"support":38,"f":[0,0,0],"w":[-26,26,-28],"xyword":"x^-1*y^-1*x*y"},
            {"idx":3,"m":6,"u":13,"support":23,"f":[2,4,0],"w":[-6,12,-20],"xyword":"x*y*x^-1*y*x"},
            {"idx":4,"m":6,"u":13,"support":10,"f":[12,0,0],"w":[-12,-12,4],"xyword":"x^6"},
            {"idx":5,"m":6,"u":13,"support":12,"f":[10,2,0],"w":[-56,-28,12],"xyword":"x^3*y*x^2"},
            {"idx":6,"m":6,"u":13,"support":13,"f":[8,4,0],"w":[-30,-30,12],"xyword":"x^3*y^2*x"},
        ],
    },
    "1152_154163": {
        "C6": [
            {"idx":1,"m":0,"u":1,"support":0,"f":[0,0,0],"w":[0,0,0]},
            {"idx":2,"m":0,"u":1,"support":0,"f":[-2,2,0],"w":[0,0,0]},
            {"idx":3,"m":0,"u":1,"support":0,"f":[2,-2,0],"w":[0,0,0]},
            {"idx":4,"m":0,"u":1,"support":13,"f":[0,-6,0],"w":[-10,4,-4]},
            {"idx":5,"m":0,"u":1,"support":18,"f":[-4,-2,0],"w":[-22,16,-8]},
            {"idx":6,"m":0,"u":1,"support":15,"f":[0,-6,0],"w":[-18,0,-12]},
        ],
        "m6": [
            {"idx":1,"m":6,"u":13,"support":10,"f":[6,0,0],"w":[0,18,-12],"xyword":"x^3"},
            {"idx":2,"m":6,"u":13,"support":24,"f":[4,2,0],"w":[-50,-16,8],"xyword":"y*x^2"},
            {"idx":3,"m":6,"u":13,"support":9,"f":[2,4,0],"w":[-42,-24,12],"xyword":"y^2*x"},
            {"idx":4,"m":6,"u":13,"support":14,"f":[0,0,0],"w":[-20,-16,4],"xyword":"x*y*x^-1*y^-1"},
            {"idx":5,"m":6,"u":13,"support":13,"f":[0,0,0],"w":[-20,-16,4],"xyword":"x^-1*y^-1*x*y"},
            {"idx":6,"m":6,"u":13,"support":21,"f":[2,-2,0],"w":[-30,30,-16],"xyword":"x*y*x*y^-1*x^-1*y^-1"},
        ],
    },
}

order_labels = {1: "identity(order1)", 3: "order3", 6: "order6", 2: "order2"}

cert = {
    "schema": "shadow-atelier/koubou83-charming-sweep/v1",
    "generated_by": "implementer (commander instruction 2026-08-22, B-3 charming-at-K sweep cert)",
    "task": "24-candidate (12 per window: 6 C6 kernel elements [m=0] + 6 m=6-layer elements [u=13]) sweep testing SURVIVES-K + legal (gamma(w) even) + charming (a(f)+a(w), b(f)+b(w) both even) via strand-tracking linking numbers (a,b,gamma) on the A1/A2 differential-definition witness.",
    "script": "scratchpad/koubou83_B3_sweep_v1.g",
    "p83_1_prediction_falsification": {
        "prediction": "P-83-1 (pre-registered): order6 elements (C6-elt4, C6-elt6, both windows) predicted DIES-AT-K.",
        "measured": "ALL 4 order6 instances (2 per window) came back SURVIVES-K, legal=true, charming=true.",
        "verdict": "P-83-1 IS FALSIFIED. Recorded honestly, not smoothed over -- the prediction was wrong, the measurement stands.",
    },
    "order_labels_C6": order_labels,
    "windows": {},
    "claim_boundary": (
        "Verdicts are about depth-K=[N,N]N^2 survival ONLY (p=2 apparatus). SURVIVES-K does not "
        "imply genuine/arithmetic. legal/charming are necessary conditions checked at this depth "
        "via linking-number invariants (a,b,gamma) of the representative f and the found witness "
        "w; charming being satisfied does not itself certify anything beyond this specific "
        "necessary-condition test. m is either 0 (C6 kernel, u=1) or 6 (m6 layer, u=13) as "
        "registered; no other m values are covered by this sweep. Grade: candidate -- A1/A2 "
        "differential-definition solve (GAP-computed, T-A/T-B validated on order3 earlier in "
        "this campaign), not yet Sol-audited, 'verified' remains reserved for Lean."
    ),
    "grade": "candidate",
    "generated_at_unix": time.time(),
}

for wid, order_list in ords.items():
    win_out = {"order_under_353_C6elt1_to_6": order_list, "candidates": []}
    for e in raw[wid]["C6"]:
        gamma_w_even = (e["w"][2] % 2 == 0)
        a_charm = ((e["f"][0] + e["w"][0]) % 2 == 0)
        b_charm = ((e["f"][1] + e["w"][1]) % 2 == 0)
        win_out["candidates"].append({
            "label": f"C6-elt{e['idx']}", "order_under_353": order_list[e["idx"]-1],
            "m": e["m"], "u": e["u"], "verdict": "SURVIVES-K",
            "witness_support_size": e["support"],
            "abgamma_f": e["f"], "abgamma_w": e["w"],
            "legal_gamma_w_even": gamma_w_even,
            "charming_a_even_and_b_even": (a_charm and b_charm),
        })
    for e in raw[wid]["m6"]:
        gamma_w_even = (e["w"][2] % 2 == 0)
        a_charm = ((e["f"][0] + e["w"][0]) % 2 == 0)
        b_charm = ((e["f"][1] + e["w"][1]) % 2 == 0)
        win_out["candidates"].append({
            "label": f"m6-elt{e['idx']}", "xy_word": e["xyword"],
            "m": e["m"], "u": e["u"], "verdict": "SURVIVES-K",
            "witness_support_size": e["support"],
            "abgamma_f": e["f"], "abgamma_w": e["w"],
            "legal_gamma_w_even": gamma_w_even,
            "charming_a_even_and_b_even": (a_charm and b_charm),
        })
    cert["windows"][wid] = win_out

with open("search/certs/koubou83_charming_sweep_v1_20260822.json", "w", encoding="utf-8") as fh:
    json.dump(cert, fh, indent=2)
    fh.write("\n")

print("WROTE search/certs/koubou83_charming_sweep_v1_20260822.json")
