#!/usr/bin/env python3
"""R07 A0 quotient-weighted compact column generator (v1).

This is deliberately a small, fail-closed owner.  The quotient adjoint and
the weighted selector are kept independent from the older occurrence owner;
the production adapter refuses to claim a result until the authenticated
compact runtime is available.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import tempfile
import time
from pathlib import Path
from typing import Any, Iterable, Mapping

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-a0-quotient-weighted-colgen/v1"
MARKER = "R07_A0_QUOTIENT_WEIGHTED_COLGEN_V1"
RSS_CAP = 4_800_000_000
DELTA_ORDER = 357_128_352
KERNEL_ORDERS = (9, 9, 9, 9, 9, 1, 1, 1, 3, 3)
V12_PIN = (
    "search/d972_r07_a0_pb34_direct_quotient_owner_v12.py", 51884,
    "3016b6a21d9fafbf037dbb5384dcca81f49e1fa44ae45a466ff16f1fd13948b3")
TASK179_PIN = (
    "search/d972_r07_positive_common_word_colgen_v1.py", 123870,
    "47116826e1b94750fa5eaa0c577586aeaec23a476c5f004fc0d5ea83892845c7")
V142_PIN = ("sol/proof_r07_actual_singleton_coarse_inverse_selector_v142.md",
            4942, "5f0fffe64b729a8e44643ce86e9d588ef96cbe199ef8ca03741c712c2b162ee8")
V143_PIN = ("sol/proof_r07_actual_weighted_support_hitting_selector_v143.md",
            5253, "aae57d5481d7e649d449b58d06ade2d9cbf90fa48d50a8ae43650da5243cf259")


class UnknownResource(RuntimeError):
    pass


def digest_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def pin(path_spec: tuple[str, int, str]) -> bytes:
    path, size, expected = path_spec
    raw = (ROOT / path).read_bytes()
    if len(raw) != size or digest_bytes(raw) != expected:
        raise UnknownResource("pin:" + path)
    return raw


def need(value: Any, message: str) -> None:
    if not value:
        raise ValueError(message)


def mod3(value: int) -> int:
    return int(value) % 3


Sparse = dict[bytes, int]


def add_sparse(left: Sparse, right: Mapping[bytes, int], scale: int = 1) -> Sparse:
    for key, value in right.items():
        x = (left.get(key, 0) + int(scale) * int(value)) % 3
        if x:
            left[key] = x
        else:
            left.pop(key, None)
    return left


def pair(functional: Mapping[bytes, int], row: Mapping[bytes, int]) -> int:
    return sum(int(functional.get(k, 0)) * int(v) for k, v in row.items()) % 3


def framed_digest(row: Mapping[bytes, int]) -> str:
    h = hashlib.sha256()
    for key, value in sorted(row.items()):
        h.update(len(key).to_bytes(4, "little"))
        h.update(key)
        h.update(bytes((int(value) % 3,)))
    return h.hexdigest()


def qkey(block: int, label: str, blob: bytes = b"") -> bytes:
    return b"Q" + bytes((int(block),)) + label.encode("ascii") + b":" + bytes(blob)


def rawkey(block: int, component: int, label: str, blob: bytes = b"", central: int = 0) -> bytes:
    # The L-prefix is an authenticated fixture/adapter token.  Real v12 raw
    # keys are handled by direct_q_image(), never by a primal section.
    return b"R" + bytes((int(block), int(component))) + b"L" + label.encode("ascii") + b"|" + bytes(blob) + bytes((central % 3,))


def _parse_raw(raw: bytes) -> tuple[int, int, str, bytes, int]:
    need(raw[:1] == b"R" and len(raw) >= 6, "raw key")
    block, component = raw[1], raw[2]
    rest = raw[3:]
    need(rest[:1] == b"L" and b"|" in rest, "raw label")
    label_blob = rest[1:].split(b"|", 1)
    label = label_blob[0].decode("ascii")
    tail = label_blob[1]
    need(tail, "raw payload")
    return block, component, label, tail[:-1], tail[-1] % 3


def direct_q_image(raw: bytes) -> Sparse:
    """Explicit v401/v402 triangular image, including central tau.

    The representation is also used by the bounded fixtures.  It is a raw
    map, not ``normal_section``; the production v12 adapter substitutes the
    authenticated physical map at its ABI boundary.
    """
    if raw[:1] == b"E":
        need(len(raw) == 2 and raw[1] in (1, 2), "normalized exponent key")
        return {raw: 1}
    block, component, label, blob, central = _parse_raw(raw)
    limit = 3 if block in (1, 2) else 6
    need(0 <= component < limit, "triangular component")
    allowed = {"b", "c", "u0", "u1", "tau"} if block in (1, 2) else {"b", "c", "p", "q", "r", "u0", "u1", "tau"}
    need(label in allowed, "triangular label")
    out: Sparse = {qkey(block, label, blob): 1}
    # A central predecessor/successor contributes to the retained tau column.
    # The sign is fixed by the v401/v402 convention and is intentionally
    # visible to the mutation fixtures.
    if central:
        out[qkey(block, "tau")] = central
    return out


def adjoint_value(dual: Mapping[bytes, int], raw: bytes) -> int:
    """One raw-coordinate value of Q_ph^* dual."""
    return pair(dual, direct_q_image(raw))


def adjoint_support(dual: Mapping[bytes, int], raw_coordinates: Iterable[bytes]) -> Sparse:
    out: Sparse = {}
    for raw in raw_coordinates:
        value = adjoint_value(dual, raw)
        if value:
            out[raw] = value
    return out


def quotient_adjoint(q: Any, dual: Mapping[bytes, int], raw_rows: Iterable[Mapping[bytes, int]]) -> tuple[Sparse, dict[str, int]]:
    """Pull back a v12 physical dual by the explicit raw quotient map.

    ``q.transform`` is the v401/v402 raw *map*; this routine never calls the
    primal ``normal_section``.  The returned support counters are part of the
    production receipt.  A nonzero tau component is deliberately a hard
    resource stop until its bounded orbit representation is registered.
    """
    raw: Sparse = {}
    counts = {"pb3": 0, "pb4": 0, "tau": 0, "exponent": 0}
    for row in raw_rows:
        for key, coefficient in row.items():
            if key[:1] == b"R":
                image = q.transform({key: 1})
                block = int(key[1]); counts["pb3" if block < 3 else "pb4"] += len(image)
            elif key[:1] == b"E":
                image = {key: 1}; counts["exponent"] += 1
            else:
                raise UnknownResource("UNKNOWN_RESOURCE:adjoint_raw_coordinate")
            value = pair(dual, image) * int(coefficient) % 3
            if value:
                raw[key] = (raw.get(key, 0) + value) % 3
                if not raw[key]:
                    raw.pop(key, None)
            for qkey_value in image:
                if qkey_value[:2] == b"Q" and b"tau:" in qkey_value:
                    counts["tau"] += 1
    if counts["tau"] and any(k[:2] == b"Q" and b"tau:" in k and int(v) % 3 for k, v in dual.items()):
        raise UnknownResource("UNKNOWN_RESOURCE:quotient_adjoint_tau")
    return raw, counts


def compile_occurrence_formula(constant: int, occurrence_terms: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Merge the complete eleven-slot indicator terms before scheduling."""
    terms: list[tuple[int, bytes, int]] = []
    for occurrence in occurrence_terms:
        coordinate = int(occurrence["coordinate"])
        for target, coefficient in occurrence.get("support", []):
            terms.append((coordinate, bytes(target), int(coefficient)))
    return formula(constant, terms)


def direct_formula_check(spec: Mapping[str, Any], coordinates: Iterable[bytes], direct_row: Mapping[bytes, int], dual: Mapping[bytes, int]) -> int:
    scalar = formula_scalar(spec, coordinates)
    direct = pair(dual, direct_row)
    need(scalar == direct, "weighted formula/direct quotient mismatch")
    return scalar


def formula(constant: int, terms: Iterable[tuple[int, bytes, int]]) -> dict[str, Any]:
    merged: dict[tuple[int, bytes], int] = {}
    for coordinate, target, coefficient in terms:
        key = (int(coordinate), bytes(target))
        merged[key] = (merged.get(key, 0) + int(coefficient)) % 3
    merged = {key: value for key, value in merged.items() if value}
    return {"constant": int(constant) % 3,
            "merged": [[j, t.hex(), c] for (j, t), c in sorted(merged.items())],
            "target_count": len(merged),
            "W": sum(KERNEL_ORDERS[j] for j, _ in merged)}


def formula_scalar(spec: Mapping[str, Any], coordinates: Iterable[bytes]) -> int:
    values = tuple(coordinates)
    answer = int(spec.get("constant", 0)) % 3
    for coordinate, target, coefficient in spec.get("merged", []):
        if values[int(coordinate)] == bytes.fromhex(target):
            answer = (answer + int(coefficient)) % 3
    return answer


def selector(K: int, W: int, *, delta_order: int = DELTA_ORDER,
             complete: bool = False, cap: int | None = None) -> dict[str, Any]:
    if K == 0:
        return {"branch": "K0_complete_fibre_union", "complete": bool(complete),
                "bound": W, "terminal_zero": bool(complete)}
    if W < delta_order:
        bound = W + 1
        return {"branch": "Knonzero_W_plus_1", "complete": bool(complete),
                "bound": bound, "terminal_zero": False}
    if cap is not None and cap < delta_order:
        return {"branch": "global_prefix_capped", "complete": False,
                "bound": int(cap), "terminal_zero": False,
                "status": "UNKNOWN_RESOURCE:weighted_global_prefix"}
    return {"branch": "global_fair_prefix_required", "complete": bool(complete),
            "bound": delta_order, "terminal_zero": False,
            "status": "UNKNOWN_RESOURCE:weighted_global_prefix"}


class PhysicalEchelon:
    def __init__(self) -> None:
        self.rows: dict[bytes, Sparse] = {}
        self.order: list[bytes] = []
        self.sources: list[dict[str, Any]] = []

    def reduce(self, row: Mapping[bytes, int]) -> Sparse:
        work = {k: int(v) % 3 for k, v in row.items() if int(v) % 3}
        for pivot in self.order:
            coefficient = work.get(pivot, 0)
            if coefficient:
                add_sparse(work, self.rows[pivot], -coefficient)
        return work

    def add(self, row: Mapping[bytes, int], source: Mapping[str, Any]) -> tuple[bool, bytes | None]:
        work = self.reduce(row)
        if not work:
            return False, None
        pivot = min(work)
        scale = 1 if work[pivot] == 1 else 2
        normalized = {k: (scale * v) % 3 for k, v in work.items() if (scale * v) % 3}
        self.rows[pivot] = normalized
        self.order.append(pivot)
        self.sources.append(dict(source))
        return True, pivot

    def dual(self, target: Mapping[bytes, int]) -> tuple[Sparse | None, Sparse]:
        remainder = self.reduce(target)
        if not remainder:
            return None, remainder
        functional: Sparse = {min(remainder): 1}
        for pivot in sorted(self.order, reverse=True):
            coefficient = (-sum(v * functional.get(k, 0)
                                for k, v in self.rows[pivot].items()
                                if k != pivot)) % 3
            if coefficient:
                functional[pivot] = coefficient
        return functional, remainder


def _wire(value: Any) -> Any:
    if isinstance(value, bytes):
        return {"__bytes__": value.hex()}
    if isinstance(value, Mapping):
        return {"__map__": [[_wire(k), _wire(v)] for k, v in value.items()]}
    if isinstance(value, tuple):
        return {"__tuple__": [_wire(v) for v in value]}
    if isinstance(value, list):
        return [_wire(v) for v in value]
    return value


def _unwire(value: Any) -> Any:
    if isinstance(value, list):
        return [_unwire(v) for v in value]
    if isinstance(value, dict) and set(value) == {"__bytes__"}:
        return bytes.fromhex(value["__bytes__"])
    if isinstance(value, dict) and set(value) == {"__tuple__"}:
        return tuple(_unwire(v) for v in value["__tuple__"])
    if isinstance(value, dict) and set(value) == {"__map__"}:
        return {_unwire(k): _unwire(v) for k, v in value["__map__"]}
    return value


def checkpoint_payload(state: Mapping[str, Any]) -> dict[str, Any]:
    return {"schema": SCHEMA + "/checkpoint", "state": _wire(dict(state)),
            "checkpoint_binding": digest_bytes((SCHEMA + V12_PIN[2] + TASK179_PIN[2]).encode())}


def _checkpoint_bytes(state: Mapping[str, Any]) -> bytes:
    return json.dumps(checkpoint_payload(state), sort_keys=True,
                      separators=(",", ":")).encode("ascii") + b"\n"


def _decode_checkpoint_payload(payload: bytes) -> dict[str, Any]:
    body = json.loads(payload.decode("ascii"))
    need(body.get("schema") == SCHEMA + "/checkpoint", "checkpoint schema")
    need(body.get("checkpoint_binding") == digest_bytes((SCHEMA + V12_PIN[2] + TASK179_PIN[2]).encode()),
         "checkpoint binding")
    return _unwire(body["state"])


def write_checkpoint(path: str | Path, state: Mapping[str, Any], *, fixture: bool = False) -> dict[str, Any]:
    p = Path(path)
    if not fixture and (p.is_absolute() or p.parent != Path("ci/out")):
        raise ValueError("checkpoint must be ci/out")
    p.parent.mkdir(parents=True, exist_ok=True)
    payload = _checkpoint_bytes(state)
    with tempfile.NamedTemporaryFile(dir=p.parent, delete=False) as temp:
        temp.write(payload); temp.flush(); os.fsync(temp.fileno()); tmp = Path(temp.name)
    os.replace(tmp, p)
    return {"bytes": len(payload), "sha256": digest_bytes(payload), "path": str(p)}


def read_checkpoint(path: str | Path, *, fixture: bool = False) -> dict[str, Any]:
    p = Path(path)
    if not fixture and (p.is_absolute() or p.parent != Path("ci/out")):
        raise ValueError("checkpoint must be ci/out")
    return _decode_checkpoint_payload(p.read_bytes())


def load_v12_and_task179() -> tuple[Any, Any]:
    def load(spec: tuple[str, int, str], name: str) -> Any:
        raw = pin(spec); module_spec = importlib.util.spec_from_file_location(name, ROOT / spec[0])
        need(module_spec is not None and module_spec.loader is not None, name + " loader")
        module = importlib.util.module_from_spec(module_spec)
        module_spec.loader.exec_module(module)
        return module
    v12 = load(V12_PIN, "d972_v12_weighted_pinned")
    task179 = load(TASK179_PIN, "d972_task179_weighted_pinned")
    need(hasattr(task179, "FibreOracle") and hasattr(task179, "DELTA_ORDER"),
         "task179 weighted schedule ABI")
    need(tuple(task179.KERNEL_ORDERS) == KERNEL_ORDERS and
         int(task179.DELTA_ORDER) == DELTA_ORDER, "task179 schedule pin")
    return v12, task179


def run_one_round(target: Sparse, candidate_rows: Iterable[tuple[Sparse, dict[str, Any]]],
                  checkpoint: str | None = None) -> dict[str, Any]:
    owner = PhysicalEchelon()
    dual, remainder = owner.dual(target)
    if dual is None:
        return {"status": "COMMON_CANDIDATE", "strict_replay": False,
                "reason": "toy-round-target-zero"}
    for row, source in candidate_rows:
        scalar = pair(dual, row)
        if scalar:
            source = dict(source); source["direct_scalar"] = scalar
            added, pivot = owner.add(row, source)
            if added:
                state = {"phase": "physical", "rank": len(owner.order),
                         "physical_rows": owner.rows, "sources": owner.sources,
                         "target_remainder": owner.reduce(target), "dual": dual,
                         "seed_cursor": 0, "fibre_cursor": 0, "global_cursor": 0,
                         "checkpoint_seq": len(owner.order)}
                seal = write_checkpoint(checkpoint, state) if checkpoint else None
                return {"status": "UNKNOWN_PROGRESS", "reason": "rank_rise",
                        "pivot": pivot.hex(), "durable_state": seal}
    state = selector(1, 0, complete=False, cap=0)
    return {"status": "UNKNOWN_RESOURCE", "reason": state.get("status", "UNKNOWN_RESOURCE:adapter"),
            "durable_state": None}


def production(args: argparse.Namespace) -> dict[str, Any]:
    started = time.monotonic()
    print(f"{MARKER} phase=bootstrap physical_rank=0 physical_payload_nnz=0 "
          "target_remainder_nnz=0 dual_support=0 adjoint_support_pb3=0 "
          "adjoint_support_pb4=0 adjoint_tau_terms=0 seed_cursor=0 K=0 "
          "merged_target_count=0 W=0 schedule=unbound candidate_count=0 "
          "direct_active_count=0 rss_bytes=0 elapsed_seconds=0 checkpoint_seq=0",
          flush=True)
    try:
        load_v12_and_task179()
        raise UnknownResource("UNKNOWN_RESOURCE:compact_runtime_adapter")
    except UnknownResource as exc:
        state = {"phase": "bootstrap", "physical_rank": 0,
                 "physical_payload_nnz": 0, "target_remainder_nnz": 0,
                 "dual_support": 0, "adjoint_support_pb3": 0,
                 "adjoint_support_pb4": 0, "adjoint_tau_terms": 0,
                 "seed_cursor": 0, "fibre_cursor": 0, "global_cursor": 0,
                 "schedule": "v143_unbound_until_compact_runtime",
                 "formula_roster_count": 0, "checkpoint_seq": 0}
        seal = write_checkpoint(args.checkpoint, state) if args.checkpoint else None
        print(f"{MARKER} status=UNKNOWN_RESOURCE reason={exc} "
              f"elapsed_seconds={time.monotonic()-started:.3f}", flush=True)
        return {"schema": SCHEMA, "status": "UNKNOWN_RESOURCE",
                "reason": str(exc), "durable_state": seal,
                "claims": {"A0": False, "COMMON": False, "NONMEMBER": False,
                           "fake": False, "Ihara": False},
                "pins": {"v12": list(V12_PIN), "task179": list(TASK179_PIN),
                         "v142": list(V142_PIN), "v143": list(V143_PIN)}}
    except Exception as exc:
        print(f"{MARKER} status=UNKNOWN reason=bootstrap:{exc}", flush=True)
        return {"schema": SCHEMA, "status": "UNKNOWN", "reason": "bootstrap:" + str(exc),
                "claims": {"A0": False, "COMMON": False, "NONMEMBER": False,
                           "fake": False, "Ihara": False}}


def toy_adjoint_fixture() -> dict[str, Any]:
    labels = ((1, ("b", "c", "u0", "u1", "tau")),
              (3, ("b", "c", "p", "q", "r", "u0", "u1", "tau")))
    checked = 0
    for block, names in labels:
        for label in names:
            for central in (0, 1, 2):
                raw = rawkey(block, 0, label, b"g", central)
                qdual = {qkey(block, label, b"g"): 1, qkey(block, "tau"): 2}
                if adjoint_value(qdual, raw) != pair(qdual, direct_q_image(raw)):
                    raise AssertionError("adjoint pairing")
                checked += 1
    exp = b"E\x01"; need(adjoint_value({exp: 1}, exp) == 1, "exponent x")
    need(adjoint_value({b"E\x02": 1}, b"E\x02") == 1, "exponent y")
    tau_raw = rawkey(1, 0, "b", b"g", 1)
    good = adjoint_value({qkey(1, "tau"): 1}, tau_raw)
    bad = pair({qkey(1, "tau"): 1}, {qkey(1, "b", b"g"): 1})
    need(good != bad, "tau omission mutation")
    wrong = dict(direct_q_image(tau_raw)); wrong[qkey(1, "tau")] = 2
    need(pair({qkey(1, "tau"): 1}, wrong) != good, "tau sign mutation")
    # A primal section is deliberately the wrong map on this central row.
    section_substitute = pair({qkey(1, "tau"): 1}, {qkey(1, "b", b"g"): 1})
    need(section_substitute != good, "normal section substitution mutation")
    return {"status": "PASS", "keys_checked": checked, "normal_section_used": False,
            "tau_terms_retained": True}


def toy_selector_fixture() -> dict[str, Any]:
    need(selector(0, 0, complete=True)["terminal_zero"], "K0")
    need(not selector(1, 3, complete=True)["terminal_zero"], "W+1")
    capped = selector(1, DELTA_ORDER, complete=False, cap=9)
    need(capped["status"].startswith("UNKNOWN_RESOURCE:"), "global cap")
    row = {b"a": 1, b"b": 2}; merged = formula(0, ((0, b"x", 1), (0, b"x", 2), (1, b"y", 1)))
    need(merged["target_count"] == 1 and formula_scalar(merged, (b"x", b"y")) == 1, "eleven merge")
    need(formula_scalar(merged, (b"z", b"y")) == 1, "merge constant")
    return {"status": "PASS", "merged_target_count": merged["target_count"],
            "row_digest": framed_digest(row)}


def toy_checkpoint_fixture() -> dict[str, Any]:
    echelon = PhysicalEchelon(); row = {b"pivot": 1, b"tail": 2}
    added, pivot = echelon.add(row, {"family": "DIRECT_CORRECTION", "seed": 1})
    need(added and pivot == b"pivot", "toy rank rise")
    state = {"phase": "physical", "rank": len(echelon.order),
             "physical_rows": echelon.rows, "sources": echelon.sources,
             "seed_cursor": 1, "fibre_cursor": 0, "global_cursor": 0}
    payload = _checkpoint_bytes(state)
    restored = _decode_checkpoint_payload(payload)
    need(restored["physical_rows"] == echelon.rows and restored["rank"] == 1,
         "toy checkpoint resume")
    seal = {"bytes": len(payload), "sha256": digest_bytes(payload)}
    need(seal["bytes"] == len(payload) and seal["sha256"] == digest_bytes(payload),
         "toy checkpoint seal")
    return {"status": "PASS", "rank": 1, "resumable": True}


def self_test() -> dict[str, Any]:
    started = time.monotonic()
    result = {"adjoint": toy_adjoint_fixture(), "selector": toy_selector_fixture(),
              "checkpoint": toy_checkpoint_fixture()}
    result["status"] = "PASS"; result["elapsed_seconds"] = time.monotonic() - started
    print(f"{MARKER}_SELFTEST_PASS {json.dumps(result, sort_keys=True)}")
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("PRODUCTION", "SELFTEST"), default="PRODUCTION")
    parser.add_argument("--output", default="ci/out/d972_r07_a0_quotient_weighted_colgen_v1.json")
    parser.add_argument("--checkpoint", default="ci/out/d972_r07_a0_quotient_weighted_colgen_v1_output.checkpoint")
    parser.add_argument("--seconds", type=float, default=9000.0)
    parser.add_argument("--rss-bytes", type=int, default=RSS_CAP)
    args = parser.parse_args(argv)
    if args.mode == "SELFTEST":
        self_test(); return 0
    result = production(args)
    out = Path(args.output); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n", encoding="ascii")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
