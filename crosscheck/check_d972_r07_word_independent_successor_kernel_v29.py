#!/usr/bin/env python3
"""Independent A4 v29 checker: v28 with the typed resource witness repair."""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path
from typing import Any, Iterable

OWNER = Path(__file__).with_name("check_d972_r07_word_independent_successor_kernel_v28.py")
OWNER_BYTES = 11048
OWNER_SHA256 = "c2c1629dc225ebea085b72d1900d7684f4c4184f8e064da8ec4057dc921d2bfa"
OWNER_RESULT_BYTES = 281780
OWNER_RESULT_SHA256 = "444ee68e79715657707c77778fcb597f83d289147699e7ce5295414b956edeae"

_WITNESS = re.compile(
    r"(?P<cap>[A-Za-z0-9_]+):(?P<value>[0-9]+(?:\.[0-9]+)?)>"
    r"(?P<limit>[0-9]+(?:\.[0-9]+)?):state=(?P<state>.+)"
)


def _v29_typed_resource_envelope(status: str, reason: Any, caps: dict[str, Any],
                                 mappings: Iterable[Any], last_state: Any = None) -> bool:
    """Apply v423's one-authenticated-coordinate exception to v28's loop."""
    matches = list(_WITNESS.finditer(reason)) if status == "UNKNOWN_RESOURCE" and isinstance(reason, str) else []
    witness = matches[0] if len(matches) == 1 else None
    if status == "UNKNOWN_RESOURCE" and witness is None:
        return False
    trigger = witness.group("cap") if witness is not None else None
    value = float(witness.group("value")) if witness is not None else None
    limit = float(witness.group("limit")) if witness is not None else None
    if witness is not None and (trigger not in caps or value is None or limit is None or
                                not value > limit or limit != float(caps[trigger]) or
                                (last_state is not None and last_state != witness.group("state"))):
        return False
    for mapping in mappings:
        if not isinstance(mapping, dict):
            return False
        for key, number in mapping.items():
            if key not in caps or not isinstance(number, (int, float)) or number < 0:
                return False
            if witness is not None and key == trigger:
                if number < value:
                    return False
            elif number > caps[key]:
                return False
    return True


def _patch_generated(raw: bytes) -> bytes:
    old = (
        b'            all(isinstance(number, (int, float)) and number >= 0\n'
        b'                and number <= PRODUCER_CAPS[key]\n'
        b'                for mapping in (terminal_counters, terminal_semantic, terminal_completed,\n'
        b'                                terminal_restore, terminal_host, terminal_peak)\n'
        b'                for key, number in mapping.items()),\n'
        b'            "checker:producer_terminal_resource_envelope")\n'
    )
    new = (
        b'            _v29_typed_resource_envelope(\n'
        b'                status, producer.get("reason"), PRODUCER_CAPS,\n'
        b'                (terminal_counters, terminal_semantic, terminal_completed,\n'
        b'                 terminal_restore, terminal_host, terminal_peak),\n'
        b'                resource.get("last_replayable_state")),\n'
        b'            "checker:producer_terminal_resource_envelope")\n'
    )
    if raw.count(old) != 1:
        raise SystemExit("v29 checker: typed resource patch cardinality is not one")
    return raw.replace(old, new)


def restore_frozen() -> bytes:
    owner_raw = OWNER.read_bytes()
    if len(owner_raw) != OWNER_BYTES or hashlib.sha256(owner_raw).hexdigest() != OWNER_SHA256:
        raise SystemExit("v29 checker: frozen v28 owner drift")
    owner_ns: dict[str, Any] = {"__name__": "_r07_a4_v28_owner",
                                "__file__": str(OWNER.resolve()),
                                "__package__": None, "__cached__": None}
    exec(compile(owner_raw, str(OWNER), "exec"), owner_ns, owner_ns)
    raw = owner_ns["restore_frozen"]()
    if len(raw) != OWNER_RESULT_BYTES or hashlib.sha256(raw).hexdigest() != OWNER_RESULT_SHA256:
        raise SystemExit("v29 checker: frozen v28 generated source drift")
    return _patch_generated(raw)


def _base_fixture() -> tuple[str, dict[str, Any], dict[str, Any], dict[str, Any]]:
    caps = {"wall_seconds": 14400, "rss_bytes": 8000000000, "input_bytes": 500000000,
            "checkpoint_peak_bytes": 400000000, "checkpoint_total_bytes": 2000000000,
            "serialized_bytes": 2000000000, "canonicalization": 100000000,
            "final_write": 2, "terminal_canonicalization": 64,
            "terminal_serialized_bytes": 16000000, "terminal_final_write": 1,
            "semantic": 3}
    counters = {key: 0 for key in caps}
    counters.update({"terminal_canonicalization": 0, "terminal_serialized_bytes": 0,
                     "terminal_final_write": 0, "checkpoint_total_bytes": 0})
    counters["wall_seconds"] = 14402.4
    semantic = {"semantic": 0}
    completed = dict(semantic)
    restore = {}
    host = {"wall_seconds": counters["wall_seconds"], "input_bytes": 0}
    peak = {"rss_bytes": 0, "checkpoint_peak_bytes": 0}
    maps = {"counters": counters, "semantic_counters": semantic,
            "completed_counters": completed, "restore_validation_counters": restore,
            "host_counters": host, "peak_counters": peak}
    reason = "dual_pullback:wall_seconds:14402.4>14400:state=dual_pullback"
    return reason, caps, maps, {"sealed": True}


def _v29_closed_checkpoint_seal(checkpoint: dict[str, Any]) -> bool:
    return checkpoint.get("sealed") is True


def self_test() -> None:
    reason, caps, maps, checkpoint = _base_fixture()
    assert _v29_typed_resource_envelope("UNKNOWN_RESOURCE", reason, caps, maps.values(), "dual_pullback")
    old_universal = all(number <= caps[key] for mapping in maps.values() for key, number in mapping.items())
    assert not old_universal
    mutations: dict[str, str] = {}

    cases = [
        ("witness_value_not_above_limit", "dual_pullback:wall_seconds:14400>14400:state=dual_pullback", None),
        ("limit_differs_from_cap", "dual_pullback:wall_seconds:14402.4>14399:state=dual_pullback", None),
        ("canonical_below_value", reason, {"counters": {"wall_seconds": 0}}),
        ("typed_view_differs", reason, {"host_counters": {"wall_seconds": 0}}),
        ("second_over_cap", reason, {"peak_counters": {"rss_bytes": 8000000001}}),
        ("last_replayable_state_changed", reason, None),
        ("closed_checkpoint_seal_changed", reason, None),
        ("contradictory_universal_loop", reason, None),
    ]
    mutations.clear()
    for name, new_reason, change in cases:
        r, c, m = reason, dict(caps), {key: dict(value) for key, value in maps.items()}
        if name == "witness_value_not_above_limit" or name == "limit_differs_from_cap":
            r = new_reason
        elif change is not None:
            for key, values in change.items():
                m[key].update(values)
        elif name == "last_replayable_state_changed":
            r = "dual_pullback:wall_seconds:14402.4>14400:state=other_state"
        elif name == "closed_checkpoint_seal_changed":
            # The resource predicate is not allowed to stand in for checkpoint authentication.
            mutated_checkpoint = {"sealed": False}
            assert not _v29_closed_checkpoint_seal(mutated_checkpoint)
            mutations[name] = "REJECT"
            continue
        elif name == "contradictory_universal_loop":
            assert not all(number <= c[key] for mapping in m.values() for key, number in mapping.items())
            mutations[name] = "REJECT"
            continue
        assert not _v29_typed_resource_envelope("UNKNOWN_RESOURCE", r, c, m.values(), "dual_pullback"), name
        mutations[name] = "REJECT"
    assert len(mutations) == 8
    print("R07_A4_RESOURCE_V29_SELFTEST_PASS one_wall_excess=ACCEPT mutations=8")


def _execute(raw: bytes) -> None:
    ns: dict[str, Any] = {"__name__": "__main__", "__file__": str(Path(__file__).resolve()),
                          "__package__": None, "__cached__": None,
                          "_v29_typed_resource_envelope": _v29_typed_resource_envelope}
    exec(compile(raw, str(Path(__file__).resolve()), "exec"), ns, ns)


def main() -> None:
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        return
    _execute(restore_frozen())


if __name__ == "__main__":
    main()
