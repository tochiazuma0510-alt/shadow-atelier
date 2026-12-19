import json, os, hashlib

REPO_ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
PATH = os.path.join(REPO_ROOT, "crosscheck", "verdicts",
                     "koubou83_survival_v3_crosscheck_v1_20260822.json")
PRODUCER_WITNESS_CHECK_PATH = "scratchpad/koubou83_v3_witness_check_v1.g"


def sha256_of(path):
    if not os.path.exists(path):
        return None
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


with open(PATH, encoding="utf-8") as f:
    data = json.load(f)

for k in ("dispute_resolution", "producer_phi_confirmation", "final_verdicts", "disagreement_root_cause"):
    assert k not in data, "%s already present -- refusing to overwrite" % k

from datetime import datetime, timezone

data["dispute_resolution"] = "word-level arbitration 2026-08-22"
data["producer_phi_confirmation"] = True
data["producer_phi_confirmation_source"] = {
    "path": PRODUCER_WITNESS_CHECK_PATH,
    "sha256": sha256_of(os.path.join(REPO_ROOT, PRODUCER_WITNESS_CHECK_PATH)),
    "note": "Producer re-ran their own Phi pipeline against this crosscheck's exported witness "
            "words (crosscheck/koubou83_survival_v3_witness_export_v1_20260822.json) and "
            "reproduced red(Phi(R1(f.w)))=0, red(Phi(R2(f.w)))=0 in both windows, per commander "
            "ruling 1438 (producer report). This script did not open/re-verify the producer script's "
            "content (independence discipline of this campaign); path/sha recorded for provenance only.",
}
data["final_verdicts"] = {
    "1152_154161": {"order2": "SURVIVES-K", "order3": "SURVIVES-K"},
    "1152_154163": {"order2": "SURVIVES-K", "order3": "SURVIVES-K"},
}
data["disagreement_root_cause"] = (
    "producer A1/A2 operator orientation (checker A vindicated by witness mapping to true "
    "word-level witness)"
)
data["dispute_resolution_note"] = (
    "This crosscheck's A1/A2 matrices did not match the producer cert's A1_matrix_bits/"
    "A2_matrix_bits (see windows.*.representatives[*].A1_match_direct/A1_match_transpose above, "
    "both False for all 4 representatives), while S1/S2 matched up to transpose and r1/r2 matched "
    "exactly. The word-level arbitration (crosscheck/gen_koubou83_survival_v3_witness_export_v1.py, "
    "commander-directed) settled this without resolving the matrix convention itself: an explicit "
    "sigma-word witness built from this crosscheck's own solution xi was checked via Phi/PBcoords/"
    "Fox2/red only (no A1/A2 matrices) by BOTH systems independently, and both reproduced "
    "red(Phi(R_i(f.w)))=0 in both windows. This is recorded here as the settling fact; the raw "
    "A1/A2 mismatch fields above are left unchanged (this addition is additive, not a correction of "
    "prior fields)."
)
data["dispute_resolution_appended_at_utc"] = datetime.now(timezone.utc).isoformat()

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("appended dispute_resolution fields OK")
print(json.dumps({
    "dispute_resolution": data["dispute_resolution"],
    "producer_phi_confirmation": data["producer_phi_confirmation"],
    "final_verdicts": data["final_verdicts"],
    "disagreement_root_cause": data["disagreement_root_cause"],
}, ensure_ascii=False, indent=2))
