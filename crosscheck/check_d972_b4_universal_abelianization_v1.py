#!/usr/bin/env python3
"""Independent structural check for the bounded B4 abelian-image receipt."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CERT = ROOT / "search/certs/d972_b4_universal_abelianization_v1_20260816.json"

def main() -> int:
    cert = json.loads(CERT.read_text(encoding="utf-8"))
    assert cert["schema"] == "d972-b4-universal-abelianization/v1"
    assert cert["status"] == "FINITE_IMAGE_CONSTRUCTED_NOT_EVALUATED"
    assert cert["relation_rows"] == 148
    assert cert["relation_mod2_rank"] == 1
    assert cert["relation_mod2_span"] == [[1, 1, 1, 1, 1, 1]]
    assert cert["abelian_finite_image"]["order"] == 32
    assert cert["abelian_finite_image"]["smith_diagonal"] == [1, 2, 2, 2, 2, 2]
    assert cert["roof_evaluation"].startswith("NOT_RUN:")
    assert cert["arithmetic_labels"] == "NOT_SUPPLIED"
    print(json.dumps({"status": "CROSSCHECKED_FINITE_IMAGE_CONSTRUCTION_ONLY", "roof_evaluation": "NOT_RUN", "a_or_b": "NOT_CLAIMED"}, sort_keys=True))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
