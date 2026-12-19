import hashlib
import json
from pathlib import Path

ROOT = Path("C:/Users/81905/Desktop/shadow-atelier")
Q3_CHIEF = ROOT / "ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json"
CERT_PATH = ROOT / "search/certs/koubou158_prodrung_v1_20260822.json"

FIXED_WORD = [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
              2, 2, 2, -1, -2, -2, 1, 1, 1, 1]


def sha_file(path):
    d = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            d.update(block)
    return d.hexdigest()


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


q3 = json.loads(Q3_CHIEF.read_text(encoding="utf-8"))
ss = q3["selected_solution"]

nabla_b_roof_matches_pin = (list(ss["typed_source_word"]) == FIXED_WORD)
require(nabla_b_roof_matches_pin, "FIXED_WORD does NOT match selected_solution.typed_source_word -- outside-witness pin FAILED")

alpha_note = {
    "isolation_of_working_level": "not required",
    "isolated_reduction": "2008.00066 Cor 3.5: exists isolated L# <= L; functoriality of "
                         "(3.24) gives I_{L#} subset I_L; T33-L2 applied at L#; no recomputation",
    "L_isolated_verified": False,
}

outside_witness_pin = {
    "roof_row_index": ss["roof_row_index"],
    "roof_key": ss["roof_key"],
    "exponent": ss["exponent"],
    "correction_index": ss["correction_index"],
    "marking_m": ss["marking_m"],
    "arithmetic_outside_by_index_three": ss["arithmetic_outside_by_index_three"],
    "source_receipt_sha256": sha_file(Q3_CHIEF),
    "nabla_b_roof_matches_pin": nabla_b_roof_matches_pin,
    "match_check_method": "list(selected_solution.typed_source_word) == FIXED_WORD (byte/"
                          "element-wise list equality), machine-checked, not asserted by hand",
    "note": "roof_row_index=37/exponent=2 is EXACTLY the roof this lane's FIXED_WORD/target6 "
            "was built from (selected_solution.correction_word==[] confirms no additional "
            "PB4-style correction was applied beyond the roof itself) -- names which of the "
            "6 canonical_roof_powers rows the T33-L2 'one element suffices' argument is "
            "actually resting on.",
}

cert = json.loads(CERT_PATH.read_text(encoding="utf-8"))
cert["alpha_note"] = alpha_note
cert["outside_witness_pin"] = outside_witness_pin

text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
CERT_PATH.write_text(text, encoding="utf-8")
readback = CERT_PATH.read_text(encoding="utf-8")
require(readback == text, "checked-write readback mismatch")
print("patched", CERT_PATH, "nabla_b_roof_matches_pin=", nabla_b_roof_matches_pin)
