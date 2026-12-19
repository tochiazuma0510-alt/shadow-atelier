#!/usr/bin/env python3
"""Deterministic replay driver for split_affine_1661_producer_v1.

The v1 immutable receipt is preserved.  This driver reruns the same frozen-v2
marking gate into versioned v2 outputs, excludes wall-clock timing from the
canonical receipt, and pins both this driver and the unchanged base producer.
"""

from __future__ import annotations

import sys

import split_affine_1661_producer_v1 as producer


DRIVER_REL = "search/split_affine_1661_producer_v2.py"
RECEIPT_REL = "search/certs/split_affine_1661_receipt_v2_20260823.json"
MANIFEST_REL = "search/certs/split_affine_1661_execution_manifest_v2_20260823.json"


def main() -> int:
    producer.RECEIPT_REL = RECEIPT_REL
    producer.MANIFEST_REL = MANIFEST_REL

    original_counter = producer.time.perf_counter
    producer.time.perf_counter = lambda: 0.0
    try:
        code = producer.main()
    finally:
        producer.time.perf_counter = original_counter
    if code != 0:
        return code

    driver_pin = producer.pin_path(producer.ROOT / DRIVER_REL)
    receipt = producer.load_json(RECEIPT_REL)
    receipt["schema"] = "split-affine-1661-producer-receipt/v2"
    receipt["artifact_kind"] = "producer-only deterministic immutable fail-closed marking receipt"
    receipt.pop("runtime", None)
    receipt["runtime_environment"] = {"python": sys.version.split()[0]}
    receipt["deterministic_replay"] = {
        "driver": driver_pin,
        "base_producer": receipt["producer"],
        "wall_clock_in_canonical_payload": False,
        "required_byte_identical_replays": 2,
        "v1_receipt_disposition": "SUPERSEDED_FOR_DETERMINISTIC_HANDOFF_NOT_OVERWRITTEN",
    }
    producer.write_json(producer.ROOT / RECEIPT_REL, receipt)
    receipt_pin = producer.pin_path(producer.ROOT / RECEIPT_REL)

    manifest = producer.load_json(MANIFEST_REL)
    manifest["schema"] = "split-affine-1661-execution-manifest/v2"
    manifest["receipt"] = receipt_pin
    manifest["deterministic_replay_driver"] = driver_pin
    manifest["base_producer"] = receipt["producer"]
    manifest["v1_output_disposition"] = "SUPERSEDED_FOR_DETERMINISTIC_HANDOFF_NOT_OVERWRITTEN"
    producer.write_json(producer.ROOT / MANIFEST_REL, manifest)
    manifest_pin = producer.pin_path(producer.ROOT / MANIFEST_REL)

    print(
        f"SPLIT1661_V2_RECEIPT {RECEIPT_REL} "
        f"sha256={receipt_pin['sha256']} bytes={receipt_pin['bytes']}"
    )
    print(
        f"SPLIT1661_V2_MANIFEST {MANIFEST_REL} "
        f"sha256={manifest_pin['sha256']} bytes={manifest_pin['bytes']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
