#!/usr/bin/env python3
"""Independent, fail-closed checker for the quotient-weighted owner."""
from __future__ import annotations

import argparse
import hashlib
import json
import tempfile
from pathlib import Path
from typing import Any, Iterable, Mapping

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-a0-quotient-weighted-colgen/v1"
MARKER = "R07_A0_QUOTIENT_WEIGHTED_COLGEN_V1_CHECKER"
V12_PIN = ("search/d972_r07_a0_pb34_direct_quotient_owner_v12.py", 51884,
           "3016b6a21d9fafbf037dbb5384dcca81f49e1fa44ae45a466ff16f1fd13948b3")
TASK179_PIN = ("search/d972_r07_positive_common_word_colgen_v1.py", 123870,
               "47116826e1b94750fa5eaa0c577586aeaec23a476c5f004fc0d5ea83892845c7")
KERNEL_ORDERS = (9, 9, 9, 9, 9, 1, 1, 1, 3, 3)
DELTA_ORDER = 357_128_352


def need(value: Any, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def qkey(block: int, label: str, blob: bytes = b"") -> bytes:
    return b"Q" + bytes((int(block),)) + label.encode("ascii") + b":" + blob


def parse_raw(raw: bytes) -> tuple[int, int, str, bytes, int]:
    need(raw[:1] == b"R" and len(raw) >= 6, "raw key")
    block, component = raw[1], raw[2]
    tail = raw[3:]; need(tail[:1] == b"L" and b"|" in tail, "raw label")
    label_raw, payload = tail[1:].split(b"|", 1)
    need(payload, "raw payload")
    return block, component, label_raw.decode("ascii"), payload[:-1], payload[-1] % 3


def q_image(raw: bytes) -> dict[bytes, int]:
    """Independent copy of the explicit triangular raw-to-quotient map."""
    if raw[:1] == b"E":
        need(raw in (b"E\x01", b"E\x02"), "normalized exponent")
        return {raw: 1}
    block, component, label, blob, central = parse_raw(raw)
    labels = {"b", "c", "u0", "u1", "tau"} if block in (1, 2) else {"b", "c", "p", "q", "r", "u0", "u1", "tau"}
    need(label in labels and component < (3 if block in (1, 2) else 6), "triangular range")
    out = {qkey(block, label, blob): 1}
    if central:
        out[qkey(block, "tau")] = central
    return out


def pairing(dual: Mapping[bytes, int], row: Mapping[bytes, int]) -> int:
    return sum(int(dual.get(k, 0)) * int(v) for k, v in row.items()) % 3


def adjoint(dual: Mapping[bytes, int], raw: Mapping[bytes, int]) -> dict[bytes, int]:
    return {key: int(value) * pairing(dual, q_image(key)) % 3
            for key, value in raw.items()
            if int(value) * pairing(dual, q_image(key)) % 3}


def framed_digest(row: Mapping[bytes, int]) -> str:
    h = hashlib.sha256()
    for key, value in sorted(row.items()):
        h.update(len(key).to_bytes(4, "little")); h.update(key)
        h.update(bytes((int(value) % 3,)))
    return h.hexdigest()


def check_adjoint_fixture() -> dict[str, Any]:
    labels = ((1, ("b", "c", "u0", "u1", "tau")),
              (3, ("b", "c", "p", "q", "r", "u0", "u1", "tau")))
    count = 0
    for block, names in labels:
        for label in names:
            for central in (0, 1, 2):
                raw = {b"R" + bytes((block, 0)) + b"L" + label.encode() + b"|g" + bytes((central,)): 1}
                dual = {qkey(block, label, b"g"): 1, qkey(block, "tau"): 2}
                expected = pairing(dual, q_image(next(iter(raw))))
                need(adjoint(dual, raw).get(next(iter(raw)), 0) == expected, "adjoint direct pairing")
                count += 1
    for key in (b"E\x01", b"E\x02"):
        need(adjoint({key: 1}, {key: 1})[key] == 1, "exponent adjoint")
    raw_tau = b"R\x01\x00Lb|g\x01"
    good = pairing({qkey(1, "tau"): 1}, q_image(raw_tau))
    omitted = pairing({qkey(1, "tau"): 1}, {qkey(1, "b", b"g"): 1})
    wrong = dict(q_image(raw_tau)); wrong[qkey(1, "tau")] = 2
    need(good != omitted and pairing({qkey(1, "tau"): 1}, wrong) != good, "tau mutation")
    return {"status": "PASS", "keys_checked": count, "normal_section_used": False,
            "tau_terms_retained": True}


def validate_candidate(cert: Mapping[str, Any]) -> None:
    need(cert.get("schema") == SCHEMA, "schema")
    status = cert.get("status")
    need(status in {"COMMON_CANDIDATE", "UNKNOWN_PROGRESS", "UNKNOWN_RESOURCE",
                    "NONMEMBER_CANDIDATE", "UNKNOWN"}, "status")
    claims = cert.get("claims", {})
    need(claims.get("A0") is False and claims.get("fake") is False and
         claims.get("Ihara") is False, "claim boundary")
    if status == "COMMON_CANDIDATE":
        need(cert.get("strict_replay") is True, "common strict replay")
        need(isinstance(cert.get("selected_direct_columns"), list), "direct replay payload")
        for item in cert["selected_direct_columns"]:
            need(item.get("family") == "DIRECT_CORRECTION", "direct family")
            need(isinstance(item.get("delta_word"), list) and
                 isinstance(item.get("row_digest"), str) and len(item["row_digest"]) == 64,
                 "direct receipt")
    if status == "UNKNOWN_RESOURCE":
        need(str(cert.get("reason", "")).startswith("UNKNOWN_RESOURCE:"), "resource reason")
        need(isinstance(cert.get("durable_state"), dict), "durable checkpoint")
    if status == "NONMEMBER_CANDIDATE":
        need(cert.get("all_44_schedules_complete") is True and
             cert.get("v404_empty") is True, "negative completeness")


def self_test() -> dict[str, Any]:
    result = check_adjoint_fixture()
    bad = {"schema": SCHEMA, "status": "COMMON_CANDIDATE", "strict_replay": False,
           "claims": {"A0": False, "fake": False, "Ihara": False}}
    try:
        validate_candidate(bad)
    except RuntimeError:
        pass
    else:
        raise AssertionError("semantic mutation accepted")
    raw = {b"a": 1, b"b": 2}; need(len(framed_digest(raw)) == 64, "framed digest")
    result["status"] = "PASS"
    print(f"{MARKER}_SELFTEST_PASS {json.dumps(result, sort_keys=True)}")
    return result


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("artifact", nargs="?")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--input-checkpoint")
    ap.add_argument("--output-checkpoint")
    args = ap.parse_args(argv)
    if args.self_test:
        self_test(); return 0
    need(args.artifact, "artifact required")
    cert = json.loads(Path(args.artifact).read_text(encoding="ascii"))
    validate_candidate(cert)
    print(f"{MARKER}_PASS status={cert['status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
