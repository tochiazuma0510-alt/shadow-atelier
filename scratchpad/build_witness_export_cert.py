import json, hashlib

with open("scratchpad/rawexport_parsed_v2.json", encoding="utf-8") as f:
    raw = json.load(f)

cert = {
  "schema": "shadow-atelier/koubou83-k3-witness-export/v1",
  "generated_by": "implementer (commander instruction 2026-08-22, object-identity-only export for "
                   "an independent cross-checker, K3/LEG-1/normal-representative campaign)",
  "purpose": "Object-identity pin only (sigma-words for f, the found K3 witness w, the LEG-1 exact "
             "(a,b,gamma)=(0,0,0) correction k, and the resulting normal representative f''=f.w.k) "
             "for an independent cross-checker to consume without reading producer code. "
             "Judgment-logic values (legal/charming/direct_verify booleans, verdict labels) are "
             "DELIBERATELY EXCLUDED per the T-REF export convention -- only the raw sigma-word "
             "identities are pinned here.",
  "encoding_self_description": {
    "sigma_word": "list of integers in {+-1,+-2}: +1=sigma1, -1=sigma1^-1, +2=sigma2, -2=sigma2^-1 "
                  "(B3=<a,b|aba=bab> generators, a=sigma1, b=sigma2), free-reduced (adjacent l,-l "
                  "cancelled) but NOT braid-relation-reduced.",
    "f_sigma": "the candidate representative f, as a sigma-word (already free-reduced).",
    "w": "the witness found by the sign-fixed F3 augmented A-differential system at the base m "
         "for that candidate (m=0 for PC-fam-n4/C6-elt2..6, m=6 for m6-elt1..6), such that f.w "
         "survives K3=[N,N]N^3 (legal+charming+direct_verify all confirmed true -- see "
         "search/certs/koubou83_survival_k3_v1_1_20260822.json for the judged verdicts).",
    "k": "the LEG-1 exact-normalization correction (an integer combination of N's own defining "
         "generating words, found via SolutionIntMat over their EXACT (a,b,gamma) integer "
         "invariants -- NOT reduced mod anything) such that f.w.k has (a,b,gamma)=(0,0,0) EXACTLY "
         "(not just modulo 3). Concatenating basisWords3[i] |c_i| times (forward if c_i>0, inverse "
         "if c_i<0) for each nonzero integer coefficient c_i found by SolutionIntMat.",
    "fpp": "f'' := f.w.k (free-reduced), the normal representative -- confirmed by the producer to "
           "have EXACT (a,b,gamma)=(0,0,0) for every row below (verified via direct ABGamma "
           "computation, not merely mod-3)."
  },
  "windows": {}
}

label_order = ["PC-fam-n4","C6-elt2","C6-elt3","C6-elt4","C6-elt5","C6-elt6",
               "m6-elt1","m6-elt2","m6-elt3","m6-elt4","m6-elt5","m6-elt6"]

for winkey in ["1152_154161", "1152_154163"]:
    rows = {}
    for label in label_order:
        key = f"{winkey}__{label}"
        if key in raw:
            rows[label] = raw[key]
    cert["windows"][winkey] = {
        "note": "PC-unit (identity shadow, f=[]) is not listed -- trivially f=w=k=fpp=[] "
                "(already (0,0,0) exactly).",
        "rows": rows
    }

path = "search/certs/koubou83_k3_witness_export_v1_20260822.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(cert, f, indent=1, ensure_ascii=False)
h = hashlib.sha256(open(path,"rb").read()).hexdigest()
print("wrote", path, "sha256=", h, len(h))
