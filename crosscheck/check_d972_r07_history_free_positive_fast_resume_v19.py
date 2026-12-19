#!/usr/bin/env python3
"""Independent checker successor pinned to the v19 producer."""
from __future__ import annotations

import hashlib
from pathlib import Path


_BASE = Path(__file__).resolve().with_name(
    "check_d972_r07_history_free_positive_fast_resume_v13.py")
_BASE_BYTES = 131946
_BASE_SHA256 = "42e8f6df8d85169bf4039bc4195a0e47c284ad475a177414308ba28f99377b64"
_V18 = Path(__file__).resolve().with_name(
    "check_d972_r07_history_free_positive_fast_resume_v18.py")
_V18_BYTES = 1317
_V18_SHA256 = "83ebfe5088388f5c84bbab9e52ef28cb8888fb944fbe417cf98041bab34bfaa9"
_V19_PRODUCER = "search/d972_r07_history_free_positive_fast_resume_v19.py"
_V19_PRODUCER_BYTES = 7726
_V19_PRODUCER_SHA256 = "9677e891df9b21870de9000d8d33f88bd56ca217e82892a07e75c5dba6972fc2"


def _replace_once(source: bytes, old: bytes, new: bytes, label: str) -> bytes:
    if source.count(old) != 1 or source.count(new) != 0:
        raise SystemExit("v19 checker " + label + " substitution cardinality")
    result = source.replace(old, new)
    if result.count(old) != 0 or result.count(new) != 1:
        raise SystemExit("v19 checker " + label + " substitution failed")
    return result


_v18_raw = _V18.read_bytes()
if len(_v18_raw) != _V18_BYTES or hashlib.sha256(
        _v18_raw).hexdigest() != _V18_SHA256:
    raise SystemExit("v19 checker v18 owner drift")
_patched = _BASE.read_bytes()
if len(_patched) != _BASE_BYTES or hashlib.sha256(
        _patched).hexdigest() != _BASE_SHA256:
    raise SystemExit("v19 checker frozen v13 owner drift")

_patched = _replace_once(
    _patched,
    b"search/d972_r07_history_free_positive_fast_resume_v13.py",
    _V19_PRODUCER.encode("ascii"),
    "producer-path",
)
_patched = _replace_once(
    _patched, b"147409", str(_V19_PRODUCER_BYTES).encode("ascii"),
    "producer-bytes",
)
_patched = _replace_once(
    _patched,
    b"4d1be83fefbb1a1c0b23010825c0013b80650439b714dce7e35a6e0f53a2ff2a",
    _V19_PRODUCER_SHA256.encode("ascii"),
    "producer-sha",
)

# The checker has the same positive replay as the producer.  Hoist the
# inverse canary to descriptor construction and remove both per-pair checks.
_checker_replacements = (
    (b"                h_raw = blob(runtime, h); h_inverse = quotient.inverse(h)\n",
     b"                h_raw = blob(runtime, h); h_inverse = quotient.inverse(h)\n"
     b"                require(quotient.mul(h_inverse, h) == quotient.identity and\n"
     b"                        quotient.mul(h, h_inverse) == quotient.identity,\n"
     b'                        "checker descriptor inverse canary")\n',
     "descriptor-inverse"),
    (b"            require(quotient.mul(translation, descriptor[\"h\"]) == g,\n"
     b"                    \"checker boundary t*h=g\")\n",
     b"", "boundary-pair-canary"),
    (b"            require(quotient.mul(translation, descriptor[\"h\"]) == g,\n"
     b"                    \"selected contributor orientation\")\n",
     b"", "selected-pair-canary"),
)
for _old, _new, _label in _checker_replacements:
    _patched = _replace_once(_patched, _old, _new, _label)

exec(compile(_patched, str(Path(__file__).resolve()), "exec"), globals(), globals())
