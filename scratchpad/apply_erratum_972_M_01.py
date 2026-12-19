"""apply_erratum_972_M_01.py

Applies ERRATUM-972-M-01 (972 specialist mathematician's first ruling,
972-01) to the two A-type sweep certs -- APPEND-ONLY, all existing
fields/values left byte-identical. Adds a single top-level
"erratum_972_M_01" object recording the three reasons the ruling gives
for superseding these certs' interpretation (NOT their raw measurements,
which stand as candidate data):

  (a) primary predicate RHS=1 is wrong -- the correct (Ad-form) predicate
      has RHS=c^m, and since ord(c)=18 (measured), testing RHS=1 for
      m=1..8 is a TAUTOLOGICAL failure of the WRONG predicate, not
      evidence about GT-pair membership.
  (b) m range 0..8 used in both certs is HALF of the true N_ord=18 (the
      "9" measured earlier was the period of the coarse/normalized-orbit
      quotient; the fine object e4's own 5 cofaces have ord=18).
  (c) f-universe was restricted to the 27 correction-fibre words alone;
      the correct universe is roof x correction = 6*27 = 162 words. The
      O-4 "mismatch" (FIXED_WORD not in the 27-word list) found in v2 was
      the CORRECT detection of this very error, not a flaw to explain
      away.

Per ruling: the phrase "GT-pair is m=0 only" is RETRACTED as a summary of
these two certs and must not be repeated as if these certs support it.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

ERRATUM = {
    "erratum_id": "ERRATUM-972-M-01",
    "issued_by": "972 specialist mathematician, first ruling (972-01)",
    "applied_at_utc": datetime.now(timezone.utc).isoformat(),
    "effect": "APPEND-ONLY -- no existing field or value in this cert was "
             "modified. This erratum supersedes the INTERPRETATION of this "
             "cert's measurements, not the raw measurements themselves.",
    "retracted_phrase": "\"GT-pair is m=0 only\" -- USE OF THIS PHRASE AS A "
                       "SUMMARY OF THIS CERT IS RETRACTED/FORBIDDEN going "
                       "forward.",
    "reasons": {
        "a_wrong_rhs": "the primary predicate tested here used RHS=1 "
                      "(word-level tau_0 substitution form); the correct "
                      "Ad-form predicate has RHS=c^m. Since ord(c)=18 "
                      "(measured this session, kappa_full(e4)), testing "
                      "RHS=1 for m=1..8 (where c^m != identity in general) "
                      "is a TAUTOLOGICAL failure of the WRONG predicate -- "
                      "it does not show m=1..8 fail to be GT-pairs, it "
                      "shows RHS=1 was never the right condition to test "
                      "for m!=0.",
        "b_half_period": "the m-range 0..8 used in both certs is HALF of "
                        "the TRUE N_ord=18 -- the '9' measured earlier in "
                        "this session was the period of a COARSE/"
                        "normalized-orbit quotient, not the fine object "
                        "e4 itself; e4's own 5 cofaces have ord=18.",
        "c_wrong_f_universe": "the f-universe swept in both certs was "
                             "restricted to the 27 correction-fibre words "
                             "alone; the CORRECT universe is "
                             "roof x correction = 6 x 27 = 162 words. "
                             "The O-4 'mismatch' found in v2 (FIXED_WORD "
                             "not a member of the 27-word list) was the "
                             "CORRECT detection of exactly this error, "
                             "not a flaw needing separate resolution.",
    },
    "successor_instrument": "A-type instrument v3 (spec = 972-01 Section4/"
                           "Section10 verbatim) -- pending falsifier CV-9 "
                           "clearance before running (per ruling, not yet "
                           "requested/cleared as of this erratum).",
}


def apply(path: Path):
    text = path.read_text(encoding="utf-8")
    d = json.loads(text)
    assert "erratum_972_M_01" not in d, f"{path} already has an erratum_972_M_01 field"
    d["erratum_972_M_01"] = ERRATUM
    new_text = json.dumps(d, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(new_text, encoding="utf-8")
    readback = tmp.read_text(encoding="utf-8")
    assert readback == new_text, "checked-write readback mismatch"
    tmp.replace(path)
    print(f"applied erratum to {path.as_posix()}")


def main():
    for rel in (
        "search/certs/d972_atype_gtpair_sweep_v1_20260822.json",
        "search/certs/d972_atype_gtpair_sweep_v2_O1O5_20260822.json",
    ):
        apply(ROOT / rel)


if __name__ == "__main__":
    main()
