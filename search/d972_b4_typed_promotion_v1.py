#!/usr/bin/env python3
"""Fail-closed promotion of a finite defect to a typed finite B4-A witness.

The input image is only a permutation image of the frozen six-generator
presentation.  It is not a PB4 shadow until the bridge receipt proves the
PB4 presentation map, all five cofaces, M, the kernel/core and
isolatedization (or an equally strong NFI/non-lift certificate), complete
source and target fibers, the original B4 GT-pair conditions, and the actual
pentagon D-tilde correspondence.  Every bridge is represented by explicit
rows and a certificate digest; a count or an SAT/low-index status alone is
rejected.

If all finite gates pass and the independently evaluated D-tilde image is
nonidentity, the result is B4_A_TYPED_FINITE_PROMOTED.  This is a finite,
typed B4-A witness only.  Global genuine/cofinal/Ihara status remains
GLOBAL_SURVIVAL_UNKNOWN unless a separate cofinal certificate is supplied;
this script never supplies that certificate.

The normal production path is GHA.  The selftest uses a one-row toy object
and performs no GAP or large computation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "search/certs/d972_b4_p2_magnus_input_v2_20260816.json"
DEFAULT_WORDS = ROOT / "search/certs/d972_b4_word_key_artifact_v1_20260816.json"

SCHEMA = "d972-b4-typed-promotion/v1"
FINITE_SCHEMA = "d972-b4-finite-image/v2"
FINITE_CHECK_SCHEMA = "d972-b4-finite-image-independent-check/v2"
LOCAL_SCHEMA = "d972-b4-u-idrel-local/v2"
LOCAL_CERTIFIED = "LOCAL_972_NORMS_REPLAY_CERTIFIED"
GLOBAL_UNKNOWN = "GLOBAL_SURVIVAL_UNKNOWN"
PROMOTED = "B4_A_TYPED_FINITE_PROMOTED"

INPUT_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
ROOF_SHA = "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
WORD_CANONICAL_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
MAP_SHA = "2832877965172167d00401dc6a8c5fdb5a49cc0c71636e4b2ddb281b5b1b560a"
FINITE_CHECKER_SHA = (
    "6f924a40610988f523859ea4e996e230952a744edd02e3d7b5694a9cb127e7c5"
)
FROZEN_RHO = [
    [-6, -5, -3],
    [3],
    [5],
    [-3, -2, -1],
    [-5, -4, -1],
    [1],
]
HEX64 = re.compile(r"^[0-9a-f]{64}$")

Word = list[int]
Perm = tuple[int, ...]


def compact(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(compact(value)).hexdigest()


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def signed_word(value: Any, alphabet: int, where: str,
                allow_empty: bool = True) -> Word:
    require(isinstance(value, list), where + " is not a word")
    require(allow_empty or bool(value), where + " is empty")
    require(all(isinstance(x, int) and not isinstance(x, bool) and
                x != 0 and abs(x) <= alphabet for x in value),
            where + " has an invalid signed letter")
    return list(value)


def proof(value: Any, where: str) -> bool:
    if not isinstance(value, dict):
        return False
    return (
        value.get("status") == "PROVED"
        and isinstance(value.get("certificate_sha256"), str)
        and bool(HEX64.fullmatch(value["certificate_sha256"]))
    )


def proof_rows(value: Any, where: str, toy: bool = False) -> bool:
    if not proof(value, where):
        return False
    rows = value.get("rows")
    if not isinstance(rows, list) or not rows:
        return False
    if not toy and not len(rows) >= 1:
        return False
    indices = [row.get("source_index") for row in rows
               if isinstance(row, dict)]
    return (
        len(indices) == len(rows)
        and all(isinstance(x, int) and x >= 1 for x in indices)
        and len(set(indices)) == len(indices)
    )


def inverse(p: Perm) -> Perm:
    out = [0] * len(p)
    for i, x in enumerate(p, 1):
        out[x - 1] = i
    return tuple(out)


def compose(p: Perm, q: Perm) -> Perm:
    require(len(p) == len(q), "permutation degree mismatch")
    return tuple(q[p[i] - 1] for i in range(len(p)))


def permutation(value: Any, where: str) -> Perm:
    require(isinstance(value, list) and bool(value), where + " is not a permutation")
    p = tuple(value)
    require(all(isinstance(x, int) and not isinstance(x, bool) for x in p),
            where + " contains a noninteger")
    require(sorted(p) == list(range(1, len(p) + 1)),
            where + " is not a permutation")
    return p


def eval_word(word: Iterable[int], images: Sequence[Perm]) -> Perm:
    require(bool(images), "empty image list")
    one = tuple(range(1, len(images[0]) + 1))
    out = one
    for letter in word:
        require(isinstance(letter, int) and letter != 0 and
                abs(letter) <= len(images), "image word alphabet drift")
        g = images[abs(letter) - 1]
        out = compose(out, inverse(g) if letter < 0 else g)
    return out


def artifact_key_string(key: Any) -> str:
    require(isinstance(key, list) and len(key) == 3, "artifact key shape")
    m, can9, can4 = key
    require(isinstance(m, int) and isinstance(can9, list) and len(can9) == 3,
            "artifact key D9 shape")
    require(isinstance(can4, list) and len(can4) == 9,
            "artifact key PSL shape")
    flat: list[str] = []
    for pair in can9:
        require(isinstance(pair, list) and len(pair) == 2 and
                all(isinstance(x, int) for x in pair), "artifact key pair")
        flat.extend(str(x) for x in pair)
    require(all(isinstance(x, int) for x in can4), "artifact key PSL entries")
    return "(" + str(m) + ";" + ",".join(flat) + ";" + ",".join(
        str(x) for x in can4) + ")"


def rho_substitute(word: Sequence[int], rho: Sequence[Sequence[int]]) -> Word:
    out: Word = []
    for letter in word:
        image = list(rho[abs(letter) - 1])
        if letter < 0:
            image = [-x for x in reversed(image)]
        for x in image:
            if out and out[-1] == -x:
                out.pop()
            else:
                out.append(x)
    return out


def free_reduce(word: Iterable[int]) -> Word:
    out: Word = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def exact_norm(f2word: Sequence[int], rho: Sequence[Sequence[int]]) -> Word:
    mapped: Word = []
    for letter in f2word:
        require(abs(letter) in (1, 2), "F2 roof alphabet drift")
        mapped.append((1 if letter > 0 else -1) if abs(letter) == 1
                     else (4 if letter > 0 else -4))
    mapped = free_reduce(mapped)
    orbit: list[Word] = []
    current = mapped
    for _ in range(5):
        orbit.append(current)
        current = rho_substitute(current, rho)
    out: Word = []
    for item in reversed(orbit):
        out = free_reduce(out + item)
    return out


def load_canonical(input_path: Path, words_path: Path,
                   toy: bool = False) -> dict[str, Any]:
    if toy:
        return {
            "toy": True,
            "input_sha256": "0" * 64,
            "word_file_sha256": "0" * 64,
            "word_canonical_sha256": "0" * 64,
            "relator_sha256": "toy",
            "roof_sha256": "toy",
            "norm_sha256": "toy",
            "target_key_digest": "toy",
            "relators": [[1]],
            "rho": [[1], [2], [3], [4], [5], [6]],
            "roofs": [[1]],
            "keys": ["toy"],
            "duplicate_map": [1],
            "unique_norms": [[1, 1, 1, 1, 1]],
        }
    require(input_path.is_file() and words_path.is_file(),
            "canonical input or word artifact is missing")
    input_file_sha = file_sha(input_path)
    words_file_sha = file_sha(words_path)
    require(input_file_sha == INPUT_SHA, "canonical input SHA drift")
    obj = json.loads(input_path.read_text(encoding="utf-8"))
    require(obj.get("schema") == "d972-b4-p2-magnus-input/v2",
            "canonical input schema drift")
    relators = obj.get("all_relators")
    roofs = obj.get("roof_words")
    rho = obj.get("rho_words")
    keys = obj.get("target_keys")
    require(isinstance(relators, list) and len(relators) == 158,
            "canonical F6 relator count drift")
    require(isinstance(roofs, list) and len(roofs) == 972,
            "canonical roof count drift")
    require(isinstance(rho, list) and len(rho) == 6,
            "canonical rho count drift")
    require(isinstance(keys, list) and len(keys) == 972,
            "canonical target-key count drift")
    relators = [signed_word(w, 6, "relator") for w in relators]
    roofs = [signed_word(w, 2, "roof") for w in roofs]
    rho = [signed_word(w, 6, "rho") for w in rho]
    require(digest(relators) == RELATOR_SHA and
            obj.get("all_relators_sha256") == RELATOR_SHA,
            "canonical relator digest drift")
    require(digest(roofs) == ROOF_SHA and
            obj.get("roof_words_sha256") == ROOF_SHA,
            "canonical roof digest drift")
    require(rho == FROZEN_RHO and
            obj.get("rho_words_source") == "universal_v2_canonical",
            "canonical rho map drift")
    target_digest = hashlib.sha256(
        ("\n".join(sorted(str(x) for x in keys)) + "\n").encode()
    ).hexdigest()
    require(target_digest == TARGET_SHA and obj.get("target_key_digest") == TARGET_SHA,
            "canonical target-key digest drift")
    word_obj = json.loads(words_path.read_text(encoding="utf-8"))
    require(word_obj.get("schema") == "d972-b4-word-key-artifact/v1" and
            word_obj.get("count") == 972 and
            word_obj.get("source_target_key_digest") == TARGET_SHA,
            "word-key artifact metadata drift")
    rows = word_obj.get("rows")
    require(isinstance(rows, list) and len(rows) == 972,
            "word-key artifact row count drift")
    require(word_obj.get("canonical_bytes_sha256") == WORD_CANONICAL_SHA,
            "word-key artifact canonical digest drift")
    artifact_pairs: set[tuple[str, tuple[int, ...]]] = set()
    for i, row in enumerate(rows):
        require(isinstance(row, list) and len(row) == 3,
                "word-key artifact row shape")
        m, key, word = row
        require(isinstance(m, int) and isinstance(word, list),
                "word-key artifact row types")
        require(key[0] == m, "word-key artifact m binding")
        artifact_pairs.add((artifact_key_string(key), tuple(signed_word(
            word, 2, "artifact word"))))
    require(len(artifact_pairs) == 972, "word-key artifact pair duplication")
    require(artifact_pairs == {(str(k), tuple(w)) for k, w in zip(keys, roofs)},
            "word-key artifact does not bind canonical rows")
    norms = [exact_norm(w, rho) for w in roofs]
    require(digest(norms) == NORM_SHA, "canonical norm digest drift")
    positions: dict[tuple[int, ...], int] = {}
    duplicate_map: list[int] = []
    unique: list[Word] = []
    for word in norms:
        key = tuple(word)
        if key not in positions:
            positions[key] = len(unique) + 1
            unique.append(word)
        duplicate_map.append(positions[key])
    require(len(unique) == 486 and digest(duplicate_map) == MAP_SHA,
            "canonical unique/duplicate map drift")
    return {
        "toy": False,
        "input_sha256": input_file_sha,
        "word_file_sha256": words_file_sha,
        "word_canonical_sha256": WORD_CANONICAL_SHA,
        "relator_sha256": RELATOR_SHA,
        "roof_sha256": ROOF_SHA,
        "norm_sha256": NORM_SHA,
        "target_key_digest": TARGET_SHA,
        "relators": relators,
        "rho": rho,
        "roofs": roofs,
        "keys": [str(x) for x in keys],
        "duplicate_map": duplicate_map,
        "unique_norms": unique,
    }


def load_finite(path: Path, canonical_data: dict[str, Any],
                toy: bool = False) -> dict[str, Any]:
    if toy:
        h = [(2, 1), (1, 2), (1, 2), (1, 2), (1, 2), (1, 2)]
        return {
            "toy": True,
            "file_sha256": "0" * 64,
            "h_images": h,
            "rho5": True,
            "relators_all_pass": True,
            "independent_status": "B4_A_SIDE_CROSSCHECKED",
            "degree": 2,
        }
    require(path.is_file(), "finite image is missing")
    obj = json.loads(path.read_text(encoding="utf-8"))
    require(obj.get("schema") == FINITE_SCHEMA,
            "finite image schema drift; typed wrapper required")
    source_sha = obj.get("source_sha256")
    require(source_sha == canonical_data["input_sha256"],
            "finite image/canonical source SHA mismatch")
    require(obj.get("target_key_digest") == TARGET_SHA and
            obj.get("all_relators_sha256") == RELATOR_SHA,
            "finite image frozen digest drift")
    require(obj.get("rho_words") == FROZEN_RHO and
            obj.get("rho_words_source") == "universal_v2_canonical" and
            obj.get("rho_words_legacy_json_mismatch") is False,
            "finite image rho source drift")
    require(obj.get("rho_words_sha256") ==
            "23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed",
            "finite image rho digest drift")
    require(obj.get("target_keys") == canonical_data["keys"],
            "finite image target-key rows drift")
    require(obj.get("word_key_artifact_sha256") == WORD_CANONICAL_SHA,
            "finite image word-key archive is not pinned")
    h_raw = obj.get("h_images")
    require(isinstance(h_raw, list) and len(h_raw) == 6,
            "finite image needs six generator images")
    h = [permutation(p, "finite image generator") for p in h_raw]
    degree = len(h[0])
    require(all(len(p) == degree for p in h), "finite image degree drift")
    require(obj.get("rho5") is True, "finite image rho^5 was not proved")
    relator_bools = obj.get("relator_bools")
    require(isinstance(relator_bools, list) and len(relator_bools) == 158 and
            all(x is True for x in relator_bools),
            "finite image does not carry all 158 relator checks")
    if obj.get("roof_words") is not None:
        require(obj.get("roof_words") == canonical_data["roofs"],
                "finite image roof words drift")
    check = obj.get("independent_check")
    require(isinstance(check, dict) and
            check.get("schema") == FINITE_CHECK_SCHEMA,
            "finite image lacks independent checker receipt")
    require(check.get("rho5") is True and check.get("relators") == "all_pass",
            "independent finite-image checks incomplete")
    require(check.get("producer_receipt_sha256") == file_sha(path),
            "finite image checker/source SHA mismatch")
    require(check.get("checker_sha256") == FINITE_CHECKER_SHA,
            "finite image checker source drift")
    status = check.get("status")
    require(status in {"B4_A_SIDE_CROSSCHECKED", "UNKNOWN_ALLPASS_CONTINUE"},
            "finite image checker status is not an accepted candidate")
    return {
        "toy": False,
        "file_sha256": file_sha(path),
        "h_images": h,
        "rho5": True,
        "relators_all_pass": True,
        "independent_status": status,
        "degree": degree,
    }


def relation_rows_complete(value: Any, expected: int | None, toy: bool) -> bool:
    if not proof_rows(value, "relation replay", toy):
        return False
    rows = value["rows"]
    if not toy and expected is not None and len(rows) != expected:
        return False
    return True


def gate(gates: list[dict[str, Any]], code: str, label: str,
         ok: bool, detail: str) -> bool:
    gates.append({"code": code, "label": label,
                  "status": "PASS" if ok else "UNKNOWN",
                  "detail": detail})
    return ok


def validate_pb4(bridge: dict[str, Any], toy: bool,
                 gates: list[dict[str, Any]]) -> bool:
    p = bridge.get("pb4_presentation")
    if not isinstance(p, dict):
        return gate(gates, "UNKNOWN_NO_PB4_SEMANTIC_MAP",
                    "PB4 presentation and U map", False,
                    "pb4_presentation object is missing")
    labels = p.get("pb4_generator_labels")
    ulabels = p.get("u_generator_labels")
    images = p.get("u_to_pb4")
    rels = p.get("pb4_relators")
    ok = (
        p.get("status") == "PROVED"
        and isinstance(labels, list) and bool(labels)
        and isinstance(ulabels, list) and len(ulabels) == 6
        and isinstance(images, list) and len(images) == 6
        and all(isinstance(w, list) and
                all(isinstance(x, int) and x != 0 for x in w)
                for w in images)
        and isinstance(rels, list) and bool(rels)
        and p.get("pb4_relator_count") == len(rels)
        and p.get("pb4_relator_sha256") == digest(rels)
        and p.get("u_relation_source_sha256") == (
            "toy" if toy else RELATOR_SHA)
        and relation_rows_complete(p.get("u_relation_replay"),
                                   158, toy)
        and proof(p.get("certificate"), "PB4 presentation")
    )
    return gate(gates, "UNKNOWN_NO_PB4_SEMANTIC_MAP",
                 "PB4 presentation and U-to-PB4 relation map", ok,
                 "six U images, pinned relator rows, and replay certificate")


def validate_cofaces(bridge: dict[str, Any], toy: bool,
                     gates: list[dict[str, Any]]) -> bool:
    faces = bridge.get("coface_maps")
    ok = isinstance(faces, list) and len(faces) == 5
    indices: list[int] = []
    if ok:
        for face in faces:
            if not isinstance(face, dict):
                ok = False
                break
            indices.append(face.get("index", -1))
            images = face.get("generator_images")
            if not (isinstance(face.get("status"), str) and
                    face.get("status") == "PROVED" and
                    isinstance(face.get("source_generator_labels"), list) and
                    isinstance(face.get("target_generator_labels"), list) and
                    isinstance(images, list) and bool(images) and
                    all(isinstance(w, list) and
                        all(isinstance(x, int) and x != 0 for x in w)
                        for w in images) and
                    relation_rows_complete(face.get("relation_replay"),
                                           None, toy) and
                    proof(face.get("certificate"), "coface")):
                ok = False
                break
    ok = ok and sorted(indices) == [1, 2, 3, 4, 5]
    compatibility = bridge.get("coface_compatibility")
    ok = ok and proof(compatibility, "coface compatibility")
    return gate(gates, "UNKNOWN_NO_FIVE_COFASE_BINDING",
                "five coface maps and relation preservation", ok,
                "all five maps and their compatibility/replay rows are required")


def validate_m(bridge: dict[str, Any], gates: list[dict[str, Any]]) -> bool:
    m = bridge.get("M_binding")
    ok = (
        isinstance(m, dict) and m.get("status") == "PROVED"
        and isinstance(m.get("definition"), str) and bool(m["definition"])
        and m.get("source_group") and m.get("target_group")
        and m.get("coface_intersection") is True
        and m.get("coface_indices") == [1, 2, 3, 4, 5]
        and m.get("normal") is True and m.get("B4_stable") is True
        and proof(m.get("certificate"), "M binding")
    )
    return gate(gates, "UNKNOWN_NO_M_BINDING", "M and five-face intersection",
                 ok, "M must be bound as an actual normal B4-stable object")


def validate_kernel(bridge: dict[str, Any], toy: bool,
                    gates: list[dict[str, Any]]) -> bool:
    k = bridge.get("kernel_core_isolatedization")
    if not isinstance(k, dict):
        return gate(gates, "UNKNOWN_NO_KERNEL_CORE_ISOLATED",
                    "kernel/core/NFI/isolatedization", False,
                    "kernel_core_isolatedization object is missing")
    ker = k.get("kernel")
    core = k.get("core")
    iso = k.get("isolatedization")
    nfi = k.get("nfi_target")
    ker_ok = (
        isinstance(ker, dict) and ker.get("status") == "PROVED"
        and ker.get("finite") is True and ker.get("normal") is True
        and ker.get("B4_stable") is True and proof(ker.get("certificate"),
                                                   "kernel")
    )
    core_ok = (
        isinstance(core, dict) and core.get("status") == "PROVED"
        and core.get("construction") == "core_of_kernel"
        and core.get("target_preserved") is True
        and proof(core.get("certificate"), "core")
    )
    iso_ok = (
        isinstance(iso, dict) and iso.get("status") == "PROVED"
        and iso.get("M_isolated") is True and
        iso.get("roof_complete") is True and
        proof(iso.get("certificate"), "isolatedization")
    )
    nfi_ok = (
        isinstance(nfi, dict) and nfi.get("status") == "PROVED"
        and nfi.get("NFI_PB4") is True and
        nfi.get("nonlift_complete") is True and
        proof(nfi.get("certificate"), "NFI")
    )
    # Isolatedization is a sufficient route.  A target-specific NFI plus a
    # complete non-lift proof is the logically equivalent alternate route.
    ok = ker_ok and core_ok and (iso_ok or nfi_ok)
    route = "isolatedization" if iso_ok else ("NFI/nonlift" if nfi_ok else "none")
    return gate(gates, "UNKNOWN_NO_KERNEL_CORE_ISOLATED",
                "kernel/core and isolatedization-or-NFI", ok,
                "kernel/core are required; accepted route=" + route)


def validate_face_core_avoidance(bridge: dict[str, Any],
                                 gates: list[dict[str, Any]]) -> bool:
    """Reject the known face-core vacuum route.

    For the canonical five deletion table, a charming f in [F2,F2] has
    D-tilde image 1 in every Q0 deletion coordinate.  The one-variable
    rows freely kill the commutator; the identity/swap rows cancel in the
    displayed five-factor product, and the one remaining swapped pair is
    killed by the charming (I)/(3.10) relation in Q0.  Thus N0 =
    intersection d_i^{-1}(M_F) is the B4-VAC target and cannot witness a
    nontrivial D-tilde.  A promotion receipt must explicitly identify a
    strictly smaller/different target and carry a paper certificate for that
    fact.
    """
    k = bridge.get("kernel_core_isolatedization")
    vac = k.get("face_core_avoidance") if isinstance(k, dict) else None
    ok = (
        isinstance(vac, dict) and vac.get("status") == "PROVED"
        and vac.get("target_is_face_core") is False
        and vac.get("target_strict_subgroup") is True
        and vac.get("M_F_charming_vacuum_checked") is True
        and proof(vac.get("certificate"), "face-core avoidance")
    )
    return gate(gates, "UNKNOWN_FACE_CORE_VACUOUS",
                "avoidance of B4-VAC face-core target", ok,
                "N0=intersection d_i^-1(M_F) is vacuous for charming D-tilde")


def validate_fibers(bridge: dict[str, Any], canonical_data: dict[str, Any],
                    toy: bool, gates: list[dict[str, Any]]) -> bool:
    f = bridge.get("fiber_completeness")
    n = 1 if toy else 972
    expected_map = canonical_data["duplicate_map"]
    expected_keys = canonical_data["keys"]
    if not isinstance(f, dict):
        return gate(gates, "UNKNOWN_NO_FULL_FIBER_COMPLETENESS",
                    "source/target full fiber", False,
                    "fiber_completeness object is missing")
    source = f.get("source_full_fiber")
    target = f.get("target_full_fiber")
    def side_ok(side: Any) -> bool:
        return (
            isinstance(side, dict) and side.get("status") == "PROVED"
            and side.get("row_count") == n
            and side.get("all_rows_enumerated") is True
            and side.get("key_digest") ==
                ("toy" if toy else TARGET_SHA)
            and side.get("keys") == expected_keys
            and proof(side.get("certificate"), "fiber side")
        )
    ok = (
        f.get("status") == "PROVED"
        and side_ok(source) and side_ok(target)
        and f.get("source_rows") == n and f.get("target_rows") == n
        and f.get("unique_rows") == (1 if toy else 486)
        and f.get("duplicate_map") == expected_map
        and f.get("duplicate_map_sha256") ==
            ("toy" if toy else MAP_SHA)
        and proof(f.get("certificate"), "fiber completeness")
        and isinstance(f.get("nonlift_check"), dict)
        and f["nonlift_check"].get("status") == "PROVED"
        and f["nonlift_check"].get("all_rows_checked") is True
        and proof(f["nonlift_check"].get("certificate"), "nonlift")
    )
    return gate(gates, "UNKNOWN_NO_FULL_FIBER_COMPLETENESS",
                "source and target full fiber plus non-lift", ok,
                "counts alone are rejected; exact keys and duplicate map are required")


def evaluate_dtilde(word: Sequence[int], h: Sequence[Perm]) -> Perm:
    """Evaluate the explicitly supplied PENT-FORM D-tilde F6 word.

    The typed lane deliberately does not infer D-tilde from the older
    reverse-rho norm constructor.  The bridge must bind the paper's actual
    D-tilde formula to an F6 word, and this independent check evaluates that
    word directly in the supplied permutation image.
    """
    return eval_word(signed_word(list(word), 6, "D-tilde F6 word"), h)


def validate_pentagon(bridge: dict[str, Any], canonical_data: dict[str, Any],
                      finite_data: dict[str, Any], toy: bool,
                      gates: list[dict[str, Any]]) -> tuple[bool, Perm | None]:
    p = bridge.get("pentagon_defect")
    n = 1 if toy else 972
    if not isinstance(p, dict):
        gate(gates, "UNKNOWN_NO_PENTAGON_D_TILDE",
             "actual pentagon D-tilde bridge", False,
             "pentagon_defect object is missing")
        return False, None
    index = p.get("row_index")
    basic = (
        p.get("status") == "PROVED" and isinstance(index, int)
        and 1 <= index <= n
        and p.get("source_key") == canonical_data["keys"][index - 1]
        and p.get("source_word") == canonical_data["roofs"][index - 1]
        and isinstance(p.get("formula_ref"), str)
        and bool(p.get("formula_ref"))
        and isinstance(p.get("formula_sha256"), str)
        and bool(HEX64.fullmatch(p["formula_sha256"]))
        and p.get("defect_type") == "PENTAGON_D_TILDE"
        and isinstance(p.get("dtilde_word"), list)
        and all(isinstance(x, int) and x != 0 for x in p["dtilde_word"])
        and proof(p.get("source_to_dtilde"), "source-to-D-tilde")
        and proof(p.get("dtilde_map_replay"), "D-tilde map")
        and proof(p.get("finite_evaluation"), "finite evaluation")
        and p.get("nonidentity") is True
    )
    if not basic:
        gate(gates, "UNKNOWN_NO_PENTAGON_D_TILDE",
             "actual pentagon D-tilde bridge", False,
             "row/key/word/formula and free-to-PB4 replay fields are incomplete")
        return False, None
    try:
        defect = evaluate_dtilde(p["dtilde_word"], finite_data["h_images"])
    except (ValueError, TypeError):
        defect = None
    one = tuple(range(1, finite_data["degree"] + 1))
    ok = (
        defect is not None and defect != one
        and p.get("defect_permutation") == list(defect)
        and p.get("finite_identity") is False
    )
    if not ok:
        gate(gates, "UNKNOWN_NO_PENTAGON_D_TILDE",
             "actual pentagon D-tilde bridge", False,
             "independently evaluated finite defect is identity or mismatched")
        return False, defect
    return gate(gates, "UNKNOWN_NO_PENTAGON_D_TILDE",
                "actual pentagon D-tilde bridge", True,
                "canonical row and independently evaluated nonidentity defect"), defect


def validate_gt_pair(bridge: dict[str, Any],
                     gates: list[dict[str, Any]]) -> bool:
    b = bridge.get("b4_gt_pair")
    required = ("hexagon_1", "hexagon_2", "pentagon", "onto",
                "representative_independence")
    ok = (
        isinstance(b, dict) and b.get("status") == "PROVED"
        and b.get("framework") == "original_2008_B4"
        and b.get("surjective") is True
        and all(proof(b.get(name), "B4 GT pair " + name) for name in required)
        and proof(b.get("certificate"), "B4 GT pair")
    )
    return gate(gates, "UNKNOWN_NO_B4_GT_PAIR",
                "original B4 GT-pair and onto conditions", ok,
                "two hexagons, pentagon, onto, and representative independence")


def promote(canonical_data: dict[str, Any], finite_data: dict[str, Any],
            bridge: dict[str, Any], local: dict[str, Any] | None = None,
            toy: bool = False) -> dict[str, Any]:
    gates: list[dict[str, Any]] = []
    n = 1 if toy else 972
    u = 1 if toy else 486
    canonical_ok = (
        canonical_data.get("toy") is toy
        and len(canonical_data["relators"]) == (1 if toy else 158)
        and len(canonical_data["rho"]) == 6
        and len(canonical_data["roofs"]) == n
        and len(canonical_data["keys"]) == n
        and len(canonical_data["duplicate_map"]) == n
        and len(canonical_data["unique_norms"]) == u
    )
    if local is not None:
        local_binding = local.get("canonical_binding")
        local_ok = (
            local.get("schema") == LOCAL_SCHEMA
            and local.get("status") == LOCAL_CERTIFIED
            and local.get("global_status") == GLOBAL_UNKNOWN
            and isinstance(local_binding, dict)
            and local_binding.get("input_sha256") == canonical_data.get("input_sha256")
            and local_binding.get("relator_sha256") == canonical_data.get("relator_sha256")
            and local_binding.get("roof_word_sha256") == canonical_data.get("roof_sha256")
            and local_binding.get("target_key_sha256") == canonical_data.get("target_key_digest")
            and local_binding.get("norm_sha256") == canonical_data.get("norm_sha256")
        )
        canonical_ok = canonical_ok and local_ok
    if not gate(gates, "UNKNOWN_NO_CANONICAL_F6_158_972",
                "canonical F6/158/rho/972 binding", canonical_ok,
                "canonical source, rows, and optional local receipt binding"):
        return result("UNKNOWN_NO_CANONICAL_F6_158_972", gates,
                      canonical_data, finite_data, None)
    finite_ok = (
        finite_data.get("rho5") is True
        and finite_data.get("relators_all_pass") is True
        and isinstance(finite_data.get("h_images"), list)
        and len(finite_data["h_images"]) == 6
        and finite_data.get("independent_status") ==
            "B4_A_SIDE_CROSSCHECKED"
    )
    if not gate(gates, "UNKNOWN_NO_TYPED_FINITE_IMAGE",
                "finite permutation image and independent checks", finite_ok,
                "six permutations, all 158 relators, rho^5, and checker receipt"):
        return result("UNKNOWN_NO_TYPED_FINITE_IMAGE", gates,
                      canonical_data, finite_data, None)
    if not validate_pb4(bridge, toy, gates):
        return result("UNKNOWN_NO_PB4_SEMANTIC_MAP", gates,
                      canonical_data, finite_data, None)
    if not validate_cofaces(bridge, toy, gates):
        return result("UNKNOWN_NO_FIVE_COFASE_BINDING", gates,
                      canonical_data, finite_data, None)
    if not validate_m(bridge, gates):
        return result("UNKNOWN_NO_M_BINDING", gates,
                      canonical_data, finite_data, None)
    if not validate_kernel(bridge, toy, gates):
        return result("UNKNOWN_NO_KERNEL_CORE_ISOLATED", gates,
                      canonical_data, finite_data, None)
    if not validate_face_core_avoidance(bridge, gates):
        return result("UNKNOWN_FACE_CORE_VACUOUS", gates,
                      canonical_data, finite_data, None)
    if not validate_fibers(bridge, canonical_data, toy, gates):
        return result("UNKNOWN_NO_FULL_FIBER_COMPLETENESS", gates,
                      canonical_data, finite_data, None)
    pent_ok, defect = validate_pentagon(bridge, canonical_data, finite_data,
                                        toy, gates)
    if not pent_ok:
        return result("UNKNOWN_NO_PENTAGON_D_TILDE", gates,
                      canonical_data, finite_data, defect)
    if not validate_gt_pair(bridge, gates):
        return result("UNKNOWN_NO_B4_GT_PAIR", gates,
                      canonical_data, finite_data, defect)
    return result(PROMOTED, gates, canonical_data, finite_data, defect)


def result(status: str, gates: list[dict[str, Any]],
           canonical_data: dict[str, Any], finite_data: dict[str, Any],
           defect: Perm | None) -> dict[str, Any]:
    return {
        "schema": SCHEMA,
        "status": status,
        "global_status": GLOBAL_UNKNOWN,
        "finite_scope": status == PROMOTED,
        "promotion": (
            "typed finite B4-A only" if status == PROMOTED
            else "none"
        ),
        "canonical_binding": {
            "input_sha256": canonical_data.get("input_sha256"),
            "word_file_sha256": canonical_data.get("word_file_sha256"),
            "word_canonical_sha256": canonical_data.get("word_canonical_sha256"),
            "relator_sha256": canonical_data.get("relator_sha256"),
            "roof_sha256": canonical_data.get("roof_sha256"),
            "norm_sha256": canonical_data.get("norm_sha256"),
            "target_key_digest": canonical_data.get("target_key_digest"),
            "generator_count": 6,
            "relator_count": 1 if canonical_data.get("toy") else 158,
            "roof_count": 1 if canonical_data.get("toy") else 972,
            "unique_norm_count": 1 if canonical_data.get("toy") else 486,
        },
        "finite_image": {
            "file_sha256": finite_data.get("file_sha256"),
            "degree": finite_data.get("degree"),
            "rho5": finite_data.get("rho5"),
            "relators_all_pass": finite_data.get("relators_all_pass"),
            "independent_status": finite_data.get("independent_status"),
        },
        "defect_permutation": list(defect) if defect is not None else None,
        "gates": gates,
        "global_blocker": (
            "No cofinal compatible family, all finite refinements, or "
            "arithmetic-image separation is supplied; Corollary-3.13/global "
            "genuine and Ihara conclusions remain unknown."
        ),
        "safe_conclusion": (
            "SAT, low-index, finite all-pass, or a fixed-U IdRel identity "
            "cannot change this receipt into global B4-B."
        ),
    }


def toy_bridge() -> dict[str, Any]:
    cert = "0" * 64
    row = [{"source_index": 1, "status": "PROVED"}]
    replay = {"status": "PROVED", "certificate_sha256": cert, "rows": row}
    faces = []
    for i in range(1, 6):
        faces.append({
            "index": i,
            "status": "PROVED",
            "source_generator_labels": ["a"],
            "target_generator_labels": ["a"],
            "generator_images": [[1]],
            "relation_replay": replay,
            "certificate": {"status": "PROVED", "certificate_sha256": cert},
        })
    side = {
        "status": "PROVED", "row_count": 1, "all_rows_enumerated": True,
        "key_digest": "toy", "keys": ["toy"],
        "certificate": {"status": "PROVED", "certificate_sha256": cert},
    }
    return {
        "schema": "d972-b4-typed-bridge/v1",
        "pb4_presentation": {
            "status": "PROVED", "pb4_generator_labels": ["a"],
            "u_generator_labels": ["u1", "u2", "u3", "u4", "u5", "u6"],
            "u_to_pb4": [[1]] * 6, "pb4_relators": [[1]],
            "pb4_relator_count": 1, "pb4_relator_sha256": digest([[1]]),
            "u_relation_source_sha256": "toy",
            "u_relation_replay": replay,
            "certificate": {"status": "PROVED", "certificate_sha256": cert},
        },
        "coface_maps": faces,
        "coface_compatibility": {"status": "PROVED", "certificate_sha256": cert},
        "M_binding": {
            "status": "PROVED", "definition": "toy M",
            "source_group": "PB4", "target_group": "Q0",
            "coface_intersection": True, "coface_indices": [1, 2, 3, 4, 5],
            "normal": True, "B4_stable": True,
            "certificate": {"status": "PROVED", "certificate_sha256": cert},
        },
        "kernel_core_isolatedization": {
            "kernel": {"status": "PROVED", "finite": True, "normal": True,
                       "B4_stable": True,
                       "certificate": {"status": "PROVED",
                                       "certificate_sha256": cert}},
            "core": {"status": "PROVED", "construction": "core_of_kernel",
                     "target_preserved": True,
                     "certificate": {"status": "PROVED",
                                     "certificate_sha256": cert}},
            "isolatedization": {"status": "PROVED", "M_isolated": True,
                                "roof_complete": True,
                                "certificate": {"status": "PROVED",
                                                "certificate_sha256": cert}},
            "face_core_avoidance": {
                "status": "PROVED", "target_is_face_core": False,
                "target_strict_subgroup": True,
                "M_F_charming_vacuum_checked": True,
                "certificate": {"status": "PROVED",
                                "certificate_sha256": cert},
            },
        },
        "fiber_completeness": {
            "status": "PROVED", "source_rows": 1, "target_rows": 1,
            "unique_rows": 1, "duplicate_map": [1],
            "duplicate_map_sha256": "toy", "source_full_fiber": side,
            "target_full_fiber": side,
            "nonlift_check": {"status": "PROVED", "all_rows_checked": True,
                              "certificate": {"status": "PROVED",
                                              "certificate_sha256": cert}},
            "certificate": {"status": "PROVED", "certificate_sha256": cert},
        },
        "pentagon_defect": {
            "status": "PROVED", "row_index": 1, "source_key": "toy",
            "source_word": [1], "formula_ref": "toy-Dtilde",
            "formula_sha256": cert,
            "defect_type": "PENTAGON_D_TILDE", "dtilde_word": [1],
            "source_to_dtilde": {"status": "PROVED",
                                 "certificate_sha256": cert},
            "dtilde_map_replay": {"status": "PROVED",
                                  "certificate_sha256": cert},
            "finite_evaluation": {"status": "PROVED",
                                  "certificate_sha256": cert},
            "nonidentity": True, "defect_permutation": [2, 1],
            "finite_identity": False,
        },
        "b4_gt_pair": {
            "status": "PROVED", "framework": "original_2008_B4",
            "surjective": True,
            "hexagon_1": {"status": "PROVED", "certificate_sha256": cert},
            "hexagon_2": {"status": "PROVED", "certificate_sha256": cert},
            "pentagon": {"status": "PROVED", "certificate_sha256": cert},
            "onto": {"status": "PROVED", "certificate_sha256": cert},
            "representative_independence": {
                "status": "PROVED", "certificate_sha256": cert},
            "certificate": {"status": "PROVED", "certificate_sha256": cert},
        },
    }


def selftest() -> None:
    canonical_data = load_canonical(DEFAULT_INPUT, DEFAULT_WORDS, toy=True)
    finite_data = load_finite(Path("toy"), canonical_data, toy=True)
    bridge = toy_bridge()
    out = promote(canonical_data, finite_data, bridge, toy=True)
    require(out["status"] == PROMOTED, "complete toy did not promote")
    require(out["global_status"] == GLOBAL_UNKNOWN,
            "toy promotion leaked global status")
    broken = json.loads(json.dumps(bridge))
    del broken["coface_maps"]
    out2 = promote(canonical_data, finite_data, broken, toy=True)
    require(out2["status"] == "UNKNOWN_NO_FIVE_COFASE_BINDING",
            "missing coface bridge was accepted")
    identity = json.loads(json.dumps(bridge))
    identity["pentagon_defect"]["defect_permutation"] = [1, 2]
    identity["pentagon_defect"]["finite_identity"] = True
    identity["pentagon_defect"]["nonidentity"] = False
    out3 = promote(canonical_data, finite_data, identity, toy=True)
    require(out3["status"] == "UNKNOWN_NO_PENTAGON_D_TILDE",
            "identity defect was promoted")
    no_b4 = json.loads(json.dumps(bridge))
    del no_b4["b4_gt_pair"]
    out4 = promote(canonical_data, finite_data, no_b4, toy=True)
    require(out4["status"] == "UNKNOWN_NO_B4_GT_PAIR",
            "missing B4 GT bridge was accepted")
    no_face = json.loads(json.dumps(bridge))
    del no_face["kernel_core_isolatedization"]["face_core_avoidance"]
    out5 = promote(canonical_data, finite_data, no_face, toy=True)
    require(out5["status"] == "UNKNOWN_FACE_CORE_VACUOUS",
            "face-core target was accepted without an avoidance proof")
    print(json.dumps({
        "status": "TYPED_PROMOTION_SELFTEST_PASS",
        "checks": 9,
        "promoted_status": PROMOTED,
        "global_status": GLOBAL_UNKNOWN,
    }, sort_keys=True))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    ap.add_argument("--words", type=Path, default=DEFAULT_WORDS)
    ap.add_argument("--finite-image", type=Path)
    ap.add_argument("--bridge", type=Path)
    ap.add_argument("--local-receipt", type=Path)
    ap.add_argument("--output", type=Path)
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)
    if args.selftest:
        selftest()
        return 0
    if args.finite_image is None or args.bridge is None or args.output is None:
        ap.error("--finite-image, --bridge, and --output are required")
    try:
        canonical_data = load_canonical(args.input.resolve(), args.words.resolve())
        finite_data = load_finite(args.finite_image.resolve(), canonical_data)
        bridge = json.loads(args.bridge.read_text(encoding="utf-8"))
        require(isinstance(bridge, dict) and
                bridge.get("schema") == "d972-b4-typed-bridge/v1",
                "typed bridge schema drift")
        local = None
        if args.local_receipt is not None:
            local = json.loads(args.local_receipt.read_text(encoding="utf-8"))
        out = promote(canonical_data, finite_data, bridge, local=local)
        rc = 0 if out["status"] == PROMOTED else 2
    except (OSError, TypeError, ValueError, KeyError, json.JSONDecodeError) as exc:
        out = {
            "schema": SCHEMA,
            "status": "UNKNOWN_INPUT_REJECTED",
            "global_status": GLOBAL_UNKNOWN,
            "finite_scope": False,
            "promotion": "none",
            "gates": [],
            "error": str(exc),
            "safe_conclusion": (
                "No B4-A/B or global genuine conclusion is available."
            ),
        }
        rc = 2
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, sort_keys=True, indent=2) + "\n",
                           encoding="utf-8")
    print(json.dumps({"status": out["status"],
                      "global_status": out["global_status"],
                      "output": str(args.output)}, sort_keys=True))
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
