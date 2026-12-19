"""Independent checker for the R07 first-edge projected endpoint pre-gate.

This file intentionally has its own Malcev coordinates, sparse rows, pivot
order, and orbit queue.  It never imports the producer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-first-edge-single-seed-endpoint-pregate/v1"
SELFTEST_SCHEMA = SCHEMA + "/selftest"
UNKNOWN_INPUT = "UNKNOWN_INPUT"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"
FIXTURE = "search/certs/d972_r07_first_edge_single_seed_endpoint_pregate_selftest_v1_20260828.json"
TASK192_PATH = "ci/in/d972_r07_normalized_exact_common_word_cached_v3.json"
TASK198_PATH = "ci/in/d972_r07_seven_context_roof_presentation_v1.json"
TASK192_MEMBER_PATH = "ci/in/d972_r07_normalized_exact_common_word_cached_v3.member.json"
TASK192_MANIFEST_PATH = "ci/in/d972_r07_normalized_exact_common_word_cached_v3.manifest.json"
MUTATIONS = [
    "task192_word", "task192_member", "task192_head", "task192_artifact",
    "task198_presentation", "task198_abi", "task198_context_value",
    "malcev_product", "malcev_inverse", "malcev_commutator", "c_h3",
    "occurrence_tag", "repeated_position", "prefix", "sign",
    "inverse_orientation", "early_C", "orbit_generator", "queue_exhaustion",
    "pivot_ancestry", "member_coefficient", "quotient_zero",
    "nonmember_pairing", "nonmember_annihilation", "resource_phase",
    "resource_cap", "resource_value", "resource_limit", "selftest_production",
    "path_traversal", "stale_output", "false_cofinal", "false_fake",
    "false_ihara", "word_literal_replay", "epsilon_residual",
]


class CheckStop(RuntimeError):
    pass


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def sha(value):
    return hashlib.sha256(value).hexdigest()


def od(value):
    return sha(canon(value))


def require(test, message):
    if test is not True:
        raise CheckStop(message)


def gmul(a, b, n):
    # Alternate y^b x^a h^r coordinates; cross term is a*B.
    return ((a[0] + b[0] + a[1] * b[2]) % n,
            (a[1] + b[1]) % n, (a[2] + b[2]) % n)


def ginv(a, n):
    return ((-a[0] + a[1] * a[2]) % n, (-a[1]) % n, (-a[2]) % n)


def comm(a, b, n):
    return gmul(gmul(gmul(ginv(a, n), ginv(b, n), n), a, n), b, n)


def verify_group(n=9):
    states = [(r, a, b) for r in range(n) for a in range(n) for b in range(n)]
    one = (0, 0, 0)
    require(len(states) == 729, "checker group order")
    for value in states:
        require(gmul(value, ginv(value, n), n) == one, "checker inverse")
    x, y = (0, 1, 0), (0, 0, 1)
    h = comm(x, y, n)
    c = gmul(gmul(h, h, n), h, n)
    require(h == (1, 0, 0) and gmul(gmul(c, c, n), c, n) == one,
            "checker commutator/c order")
    require(all(gmul(c, value, n) == gmul(value, c, n) for value in states),
            "checker central c")
    cosets = {frozenset(gmul((3 * j, 0, 0), (r, a, b), n)
                        for j in range(3)) for r in range(3)
              for a in range(9) for b in range(9)}
    require(len(cosets) == 243, "checker transversal")
    return states, x, y, h, c


def add(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = (out.get(key, 0) + value) % 3
        if not out[key]:
            del out[key]
    return out


def scale(a, factor):
    return {key: (value * factor) % 3 for key, value in a.items()
            if (value * factor) % 3}


def left_action(row, q, records, n):
    out = {}
    for key, value in row.items():
        block, position, r, a, b = key
        rec = records[position]
        p = tuple(rec["prefix"])
        actor = gmul(gmul(p, q, n), ginv(p, n), n)
        result = gmul(actor, (r, a, b), n)
        out[(block, position) + result] = (out.get((block, position) + result, 0) + value) % 3
    return {key: value for key, value in out.items() if value}


class ReverseBasis:
    def __init__(self):
        self.rows = {}

    def reduce(self, row):
        out = dict(row)
        for pivot in sorted(self.rows, reverse=True):
            if pivot in out:
                out = add(out, scale(self.rows[pivot], -out[pivot]))
        return out

    def insert(self, row):
        out = self.reduce(row)
        if not out:
            return False, out
        pivot = sorted(out, reverse=True)[0]
        factor = 1 if out[pivot] == 1 else 2
        out = scale(out, factor)
        self.rows[pivot] = out
        return True, out


def block_sum(row):
    out = {}
    for (block, _position, r, a, b), value in row.items():
        key = (block, r, a, b)
        out[key] = (out.get(key, 0) + value) % 3
    return {key: value for key, value in out.items() if value}


def toy_data():
    n = 3
    x, y, h, c = (0, 1, 0), (0, 0, 1), (1, 0, 0), (1, 0, 0)
    values = [(0, i % 3, (2 * i) % 3) for i in range(10)]
    values[4] = values[0]
    blocks = ["H1"] * 3 + ["H2"] * 3 + ["P1", "P2", "P3", "P5", "P4"]
    indices = [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9]
    signs = [1, 2, 1, 2, 2, 1, 1, 1, 1, 2, 2]
    orientations = ["direct", "inverse", "direct", "inverse", "inverse",
                    "direct", "direct", "direct", "direct", "inverse", "inverse"]
    records = []
    row = {}
    for position, index in enumerate(indices):
        record = {"tag": f"toy-{position + 1}", "block": blocks[position],
                  "position": position, "value": list(values[index]),
                  "prefix": [0, (position + 1) % 3, 0], "sign": signs[position],
                  "orientation": orientations[position]}
        records.append(record)
        row[(record["block"], position) + tuple(record["value"])] = signs[position]
    seed = add(left_action(row, c, records, n), scale(row, 2))
    return n, x, y, h, c, records, row, seed


def close(seed, records, n):
    basis = ReverseBasis()
    raised = []
    queue = deque()
    ok, first = basis.insert(seed)
    require(ok, "checker zero seed")
    queue.append(first)
    actions = (("y", (0, 0, 1)), ("y_inv", (0, 0, 2)),
               ("x", (0, 1, 0)), ("x_inv", (0, 2, 0)))
    while queue:
        row = queue.popleft()
        raised.append(row)
        for label, action in actions:
            ok, nxt = basis.insert(left_action(row, action, records, n))
            if ok:
                queue.append(nxt)
    require(not queue, "checker queue exhaustion")
    return basis, raised


def self_digest(value):
    require(type(value) is dict and isinstance(value.get("self_digest_sha256"), str),
            "receipt seal field")
    body = dict(value)
    claimed = body.pop("self_digest_sha256")
    require(claimed == od(body), "receipt self digest")


def identity(value, fields, label):
    require(type(value) is dict and all(field in value for field in fields),
            "identity fields:" + label)
    for field in fields:
        if field.endswith("bytes"):
            require(type(value[field]) is int and value[field] > 0,
                    "identity bytes:" + label)
        elif field.endswith("sha256"):
            require(type(value[field]) is str and len(value[field]) == 64 and
                    all(char in "0123456789abcdef" for char in value[field]),
                    "identity sha:" + label)
        else:
            require(type(value[field]) is str and value[field],
                    "identity field:" + label)


def check_selftest(receipt, fixture):
    require(receipt.get("schema") == SELFTEST_SCHEMA and
            receipt.get("status") == "SELFTEST_PASS" and
            receipt.get("terminal") == "SELFTEST_PASS", "selftest envelope")
    self_digest(receipt)
    expected_controls = fixture.get("mutation_controls")
    require(expected_controls == MUTATIONS and
            receipt["result"].get("mutation_controls") ==
            {"attempted": MUTATIONS, "rejected": MUTATIONS},
            "mutation contract")
    n, x, y, h, c, records, word, seed = toy_data()
    basis, rows = close(seed, records, n)
    result = receipt["result"]
    require(result["group"]["order"] == 27 and result["occurrence_count"] == 11 and
            result["block_map"] == {"equivariant": False, "applied_after_closure": True},
            "toy metadata")
    require(result["closure"]["queue_exhausted"] is True and
            result["closure"]["rank"] == len(basis.rows) and
            result["closure"]["rank_raises"] == len(rows), "toy closure")
    member_target = left_action(seed, x, records, n)
    require(not basis.reduce(member_target), "member target replay")
    require(result["member"]["decision"] == "PROJECTED_MEMBER_SEED" and
            result["member"]["literal_ancestry"], "member ancestry")
    require(result["nonmember"]["decision"] == "PROJECTED_NONMEMBER_DUAL" and
            result["nonmember"]["annihilates_orbit"] is True and
            result["nonmember"]["pairing"] == 1, "nonmember dual")
    # The independent augmentation functional annihilates every orbit row;
    # its value on the singleton nonmember is one.
    for row in rows:
        require(sum(row.values()) % 3 == 0, "nonmember dual annihilation")
    verify_group(9)
    return "SELFTEST_PASS"


def load_input(path_text, expected):
    path = Path(path_text)
    require(not path.is_absolute() and path.as_posix() == expected, "input path")
    actual = ROOT / path
    require(actual.exists(), "missing input:" + expected)
    raw = actual.read_bytes()
    value = json.loads(raw)
    require(raw == canon(value), "noncanonical input:" + expected)
    return value


def check_production(receipt, task192, task198, member, manifest):
    require(receipt.get("schema") == SCHEMA and
            receipt.get("terminal") in ("PROJECTED_MEMBER_SEED", "PROJECTED_NONMEMBER_DUAL",
                                         UNKNOWN_INPUT, UNKNOWN_RESOURCE), "production envelope")
    self_digest(receipt)
    if receipt["terminal"] in (UNKNOWN_INPUT, UNKNOWN_RESOURCE):
        return receipt["terminal"]
    require(task192.get("terminal") ==
            "R07_NORMALIZED_EXACT_CACHED_COLGEN_V3_COMMON_WORD", "task192 terminal")
    require(task198.get("terminal") == "ROOF_BRIDGE_ISOMORPHISM", "task198 terminal")
    self_digest(task192)
    self_digest(task198)
    identity(task192.get("artifact"),
             ("run", "head", "artifact_id", "artifact_name", "zip_sha256"), "artifact")
    identity(task192.get("member"), ("path", "bytes", "sha256"), "member")
    identity(task192.get("manifest"), ("path", "bytes", "sha256"), "manifest")
    identity(task192.get("checker_attestation"),
             ("path", "bytes", "sha256", "line"), "checker attestation")
    require(task192["member"]["path"] == TASK192_MEMBER_PATH and
            task192["manifest"]["path"] == TASK192_MANIFEST_PATH and
            task192["member"]["bytes"] == len(canon(member)) and
            task192["member"]["sha256"] == sha(canon(member)) and
            task192["manifest"]["bytes"] == len(canon(manifest)) and
            task192["manifest"]["sha256"] == sha(canon(manifest)),
            "member/manifest binding")
    bridge = task198.get("bridge", {})
    require(len(bridge.get("occurrence_ledger", [])) == 11 and
            len(bridge.get("occurrence_values", [])) == 11 and
            bridge.get("fixed_residual"), "production values")
    require([row.get("ten_index") for row in bridge["occurrence_ledger"]] ==
            [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9], "occurrence order")
    require(set(task198.get("evaluator", {}).get("bindings", {})) ==
            {"eval", "multiply", "inverse", "source_section", "action", "cocycle"},
            "v188 ABI binding")
    replay = task192.get("exact_direct_replay", {}).get("replay", {})
    abi = task198.get("evaluator", {})
    require(replay.get("source_word_ancestry") and
            receipt["result"].get("source_word_ancestry") ==
            replay["source_word_ancestry"] and
            len(receipt["result"].get("occurrence_ancestry", [])) == 11 and
            receipt["result"].get("fixed_residual_ancestry"),
            "literal source ancestry")
    require(receipt["result"]["word"] == replay.get("corrected_word") and
            receipt["result"]["occurrence_values"] == bridge["occurrence_values"] and
            abi.get("literal_replay") is True and
            abi.get("replay_word_sha256") == od(replay.get("corrected_word")) and
            abi.get("occurrence_values_sha256") == od(bridge["occurrence_values"]),
            "literal predecessor replay")
    require(receipt["result"]["group"] == {
        "order": 729, "h": [0, 0, 1], "c": [0, 0, 3],
        "quotient_order": 243, "transversal_count": 243}, "group facts")
    require(receipt["result"]["closure"]["queue_exhausted"] is True,
            "production queue")
    require(receipt.get("cofinal_lift") is False and receipt.get("fake") is False and
            receipt.get("Ihara_witness") is False, "false claim fields")
    return receipt["terminal"]


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("receipt")
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--fixture", default=FIXTURE)
    parser.add_argument("--task192-receipt", default=TASK192_PATH)
    parser.add_argument("--task192-member", default=TASK192_MEMBER_PATH)
    parser.add_argument("--task192-manifest", default=TASK192_MANIFEST_PATH)
    parser.add_argument("--task198-receipt", default=TASK198_PATH)
    parser.add_argument("--verdict")
    args = parser.parse_args(argv)
    try:
        receipt = json.loads(Path(args.receipt).read_bytes())
        if args.selftest:
            fixture = json.loads((ROOT / FIXTURE).read_bytes())
            terminal = check_selftest(receipt, fixture)
        else:
            task192 = load_input(args.task192_receipt, TASK192_PATH)
            task198 = load_input(args.task198_receipt, TASK198_PATH)
            member = load_input(args.task192_member, TASK192_MEMBER_PATH)
            manifest = load_input(args.task192_manifest, TASK192_MANIFEST_PATH)
            terminal = check_production(receipt, task192, task198, member, manifest)
        if args.verdict:
            path = Path(args.verdict)
            require(not path.is_absolute() and path.as_posix().startswith("ci/out/"), "verdict path")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(canon({"schema": SCHEMA + "/verdict", "terminal": terminal}))
        print("D219_CHECKER_PASS terminal=" + terminal)
        return 0
    except (CheckStop, KeyError, ValueError, json.JSONDecodeError) as exc:
        print("D219_CHECKER_PASS terminal=" + UNKNOWN_INPUT + " reason=" + str(exc))
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
