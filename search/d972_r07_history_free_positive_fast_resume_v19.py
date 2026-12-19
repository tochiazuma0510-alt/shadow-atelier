#!/usr/bin/env python3
"""A0 v19 hot-path successor, preserving the v18/v13 owner arithmetic."""
from __future__ import annotations

import hashlib
from pathlib import Path


_ROOT = Path(__file__).resolve().parents[1]
_BASE = Path(__file__).resolve().with_name(
    "d972_r07_history_free_positive_fast_resume_v13.py")
_BASE_BYTES = 147409
_BASE_SHA256 = "4d1be83fefbb1a1c0b23010825c0013b80650439b714dce7e35a6e0f53a2ff2a"
_V18 = Path(__file__).resolve().with_name(
    "d972_r07_history_free_positive_fast_resume_v18.py")
_V18_BYTES = 2557
_V18_SHA256 = "55505c6b59ebc9cc61c12c0229668509a2fcf7530ca14dbd791a8b18a95c5433"


def _replace_once(source: bytes, old: bytes, new: bytes, label: str) -> bytes:
    if source.count(old) != 1 or source.count(new) != 0:
        raise SystemExit("v19 " + label + " substitution cardinality")
    result = source.replace(old, new)
    if result.count(old) != 0 or result.count(new) != 1:
        raise SystemExit("v19 " + label + " substitution failed")
    return result


if len(_V18.read_bytes()) != _V18_BYTES or hashlib.sha256(
        _V18.read_bytes()).hexdigest() != _V18_SHA256:
    raise SystemExit("v19 v18 correctness owner drift")
_patched = _BASE.read_bytes()
if len(_patched) != _BASE_BYTES or hashlib.sha256(
        _patched).hexdigest() != _BASE_SHA256:
    raise SystemExit("v19 frozen v13 arithmetic owner drift")

# These are the complete v18 correctness/checkpoint substitutions.  The
# boundary cap is changed only by the v19 hot-path cap replacement below.
_v18_replacements = (
    (b'"boundary_pairs": 8_000_000,',
     b'"boundary_pairs": 80_000_000,'),
    (b"                    selftest: dict[str, Any] | None) -> dict[str, Any]:",
     b"                    selftest: dict[str, Any] | None,\n"
     b"                    light_input_sha256: str | None = None) -> dict[str, Any]:"),
    (b'        "source": source, "source_snapshots": None if registry is None else registry.public(),\n'
     b'        "monitor": None if meter is None else meter.public(),',
     b'        "source": source, "source_snapshots": None if registry is None else registry.public(),\n'
     b'        "light_input_sha256": light_input_sha256,\n'
     b'        "monitor": None if meter is None else meter.public(),'),
    (b"            meter, None, None if search is None else search.boundary.public(), selftest)",
     b"            meter, None, None if search is None else search.boundary.public(), selftest,\n"
     b"            None if runtime is None else runtime.get(\"light_input_sha256\"))"),
    (b"                                  meter, reference, boundary_public, selftest)",
     b"                                  meter, reference, boundary_public, selftest,\n"
     b"                                  None if runtime is None else runtime.get(\"light_input_sha256\"))"),
    (b'        "heavy_input_sha256": None, "heavy_complete": False,\n'
     b'        "triangular_certificate": triangular,',
     b'        "heavy_input_sha256": None, "heavy_complete": False,\n'
     b'        "heavy_reconstructible": False,\n'
     b'        "triangular_certificate": triangular,'),
)
for _old, _new in _v18_replacements:
    _patched = _replace_once(_patched, _old, _new, "v18")

_v19_replacements = (
    # Only the boundary-pair resource is raised.
    (b'"boundary_pairs": 80_000_000,',
     b'"boundary_pairs": 500_000_000,',
     "boundary-cap"),
    # Descriptor construction owns the inverse canaries once for all epochs.
    (b"                h_inverse = quotient.inverse(h)\n",
     b"                h_inverse = quotient.inverse(h)\n"
     b"                require(quotient.mul(h_inverse, h) == quotient.identity and\n"
     b"                        quotient.mul(h, h_inverse) == quotient.identity,\n"
     b'                        "descriptor inverse canary")\n',
     "descriptor-inverse"),
    # The cache is process-local and survives only while a persistent worker
    # survives.  It is keyed by the exact block and raw blob.
    (b"_FORK_DEADLINE = 0.0\n\n\ndef _worker_accumulate",
     b"_FORK_DEADLINE = 0.0\n"
     b"_FORK_DECODE_CACHE: dict[tuple[int, bytes], Any] = {}\n\n"
     b"def _worker_accumulate",
     "worker-cache-global"),
    (b"            rows.append((raw, coefficient,\n"
     b"                         live.unpack_element(runtime, raw, block)))",
     b"            cache_key = (block, raw)\n"
     b"            if cache_key not in _FORK_DECODE_CACHE:\n"
     b"                _FORK_DECODE_CACHE[cache_key] = live.unpack_element(\n"
     b"                    runtime, raw, block)\n"
     b"            rows.append((raw, coefficient, _FORK_DECODE_CACHE[cache_key]))",
     "worker-decode-cache"),
    (b"        require(quotient.mul(translation, descriptor[\"h\"]) == g,\n"
     b"                \"worker t*h=g\")\n",
     b"",
     "worker-pair-canary"),
    (b"                require(quotient.mul(translation, descriptor[\"h\"]) == g,\n"
     b"                        \"parent t*h=g\")\n",
     b"",
     "parent-pair-canary"),
    # exact_dual accepts the already reduced target and DAG node.  Its
    # annihilator replay remains mandatory before the dual is returned.
    (b"    def exact_dual(self, target: dict[bytes, int]) -> tuple[dict[bytes, int],\n"
     b"                                                            dict[bytes, int],\n"
     b"                                                            dict[str, int]]:\n"
     b"        remainder, solution_node = self.reduce(target)\n",
     b"    def exact_dual(self, target: dict[bytes, int],\n"
     b"                   known_remainder: dict[bytes, int] | None = None,\n"
     b"                   known_solution_node: int | None = None) -> tuple[dict[bytes, int],\n"
     b"                                                            dict[bytes, int],\n"
     b"                                                            dict[str, int]]:\n"
     b"        if known_remainder is None:\n"
     b"            remainder, solution_node = self.reduce(target)\n"
     b"        else:\n"
     b"            remainder, solution_node = known_remainder, known_solution_node\n"
     b"            require(remainder and isinstance(solution_node, int) and\n"
     b"                    0 <= solution_node < len(self.ancestry.nodes),\n"
     b'                    "replayed target reduction")\n',
     "dual-input"),
    (b"            if dual is None:\n"
     b"                dual, exact_remainder, exact_solution_node = self.reducer.exact_dual(self.target)\n",
     b"            if dual is None:\n"
     b"                dual, exact_remainder, exact_solution_node = self.reducer.exact_dual(\n"
     b"                    self.target, remainder, solution_node)\n",
     "dual-hot-loop"),
    # Keep the existing rate limit; only extend the one line with counters.
    (b'            print("A0_PROGRESS side=producer phase=" + str(phase) +\n'
     b'                  " elapsed_seconds=" + str(int(elapsed)), flush=True)',
     b'            print("A0_PROGRESS side=producer phase=" + str(phase) +\n'
     b'                  " elapsed_seconds=" + str(int(elapsed)) +\n'
     b'                  " boundary_pairs=" + str(self.counters["boundary_pairs"]) +\n'
     b'                  " candidate_words=" + str(self.counters["candidate_words"]) +\n'
     b'                  " retained_columns=" + str(self.counters["retained_columns"]) +\n'
     b'                  " dag_nodes=" + str(self.counters["dag_node_allocations"]), flush=True)',
     "progress-counters"),
)
for _old, _new, _label in _v19_replacements:
    _patched = _replace_once(_patched, _old, _new, _label)

exec(compile(_patched, str(Path(__file__).resolve()), "exec"), globals(), globals())
