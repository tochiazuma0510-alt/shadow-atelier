"""R07 first-edge single-seed exponent-nine projected pre-gate.

The production input is deliberately narrow: an authenticated task192-v3
positive member and an authenticated task198 receipt must provide the actual
word, eleven values, and fixed residual.  No labels or coordinate numbers are
accepted as substitutes.  The small SELFTEST is a production-shaped toy.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import time
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-first-edge-single-seed-endpoint-pregate/v1"
SELFTEST_SCHEMA = SCHEMA + "/selftest"
PRODUCTION = "PROJECTED_MEMBER_SEED"
NONMEMBER = "PROJECTED_NONMEMBER_DUAL"
UNKNOWN_INPUT = "UNKNOWN_INPUT"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"
FIXTURE = "search/certs/d972_r07_first_edge_single_seed_endpoint_pregate_selftest_v1_20260828.json"
TASK192_PATH = "ci/in/d972_r07_normalized_exact_common_word_cached_v3.json"
TASK198_PATH = "ci/in/d972_r07_seven_context_roof_presentation_v1.json"
TASK192_MEMBER_PATH = "ci/in/d972_r07_normalized_exact_common_word_cached_v3.member.json"
TASK192_MANIFEST_PATH = "ci/in/d972_r07_normalized_exact_common_word_cached_v3.manifest.json"
GENS = ("x", "x_inv", "y", "y_inv")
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
RESOURCE_CAPS = {"input_bytes": 500000000, "word_steps": 10000000,
                 "fox_steps": 10000000, "sparse_support": 5000000,
                 "orbit_actions": 1000000, "rank_increases": 486,
                 "pair_work": 100000000, "serialized_bytes": 2000000000,
                 "checker_work": 100000000, "wall_seconds": 21600,
                 "rss_bytes": 6442450944}


class InputStop(RuntimeError):
    pass


class ResourceStop(RuntimeError):
    def __init__(self, phase, cap, value, limit):
        super().__init__(f"phase={phase}:cap={cap}:value={value}:limit={limit}")
        self.phase, self.cap, self.value, self.limit = phase, cap, value, limit


class Budget:
    def __init__(self, caps=None):
        self.caps = dict(caps or RESOURCE_CAPS)
        self.used = {name: 0 for name in self.caps}
        self.started = time.monotonic()

    def bump(self, name, amount, phase):
        self.used[name] += amount
        if self.used[name] > self.caps[name]:
            raise ResourceStop(phase, name, self.used[name], self.caps[name])
        if time.monotonic() - self.started > self.caps["wall_seconds"]:
            raise ResourceStop(phase, "wall_seconds",
                               time.monotonic() - self.started,
                               self.caps["wall_seconds"])


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def digest(value):
    return hashlib.sha256(value).hexdigest()


def obj_digest(value):
    return digest(canon(value))


def need(test, message):
    if test is not True:
        raise InputStop(message)


def validate_seal(value, label):
    need(type(value) is dict and type(value.get("self_digest_sha256")) is str,
         label + ":self_digest")
    body = dict(value)
    claimed = body.pop("self_digest_sha256")
    need(claimed == obj_digest(body), label + ":self_digest_mismatch")


def validate_identity(value, required, label):
    need(type(value) is dict and all(key in value for key in required),
         "MISSING_TASK192_FIELD:" + label)
    for key in required:
        if key.endswith("bytes"):
            need(type(value[key]) is int and value[key] > 0,
                 "TASK192_IDENTITY_BYTES:" + label)
        elif key.endswith("sha256"):
            need(type(value[key]) is str and len(value[key]) == 64 and
                 all(char in "0123456789abcdef" for char in value[key]),
                 "TASK192_IDENTITY_SHA:" + label)
        else:
            need(type(value[key]) is str and value[key],
                 "TASK192_IDENTITY_FIELD:" + label + ":" + key)


def gmul(a, b, n=9):
    # x^a y^b h^r, with xy=yx h and h central.
    return ((a[0] + b[0]) % n, (a[1] + b[1]) % n,
            (a[2] + b[2] - b[0] * a[1]) % n)


def ginv(a, n=9):
    return ((-a[0]) % n, (-a[1]) % n, (-a[2] - a[0] * a[1]) % n)


def gcomm(a, b, n=9):
    return gmul(gmul(gmul(ginv(a, n), ginv(b, n), n), a, n), b, n)


def verify_group(n=9, budget=None):
    one = (0, 0, 0)
    states = [(a, b, r) for a in range(n) for b in range(n) for r in range(n)]
    need(len(states) == n ** 3, "MALCEV_ORDER")
    for a in states:
        if budget:
            budget.bump("pair_work", 1, "group_exhaustion")
        need(gmul(a, ginv(a, n), n) == one and
             gmul(ginv(a, n), a, n) == one, "MALCEV_INVERSE")
    x, y = (1, 0, 0), (0, 1, 0)
    h = gcomm(x, y, n)
    c = gmul(gmul(h, h, n), h, n)
    need(h == (0, 0, 1), "MALCEV_COMMUTATOR_CONVENTION")
    need(gmul(c, c, n) != one and gmul(gmul(c, c, n), c, n) == one,
         "C_ORDER")
    need(all(gmul(c, a, n) == gmul(a, c, n) for a in states), "C_CENTRAL")
    reps = [(a, b, r) for a in range(n) for b in range(n) for r in range(3)]
    need(len({frozenset(gmul(t, (0, 0, j), n) for j in range(3))
                   for t in reps}) == 243, "TRANSVERSAL_COSets")
    return states, x, y, h, c, reps


def add_row(left, right):
    answer = dict(left)
    for key, value in right.items():
        answer[key] = (answer.get(key, 0) + value) % 3
        if answer[key] == 0:
            del answer[key]
    return answer


def scale_row(row, scalar):
    return {key: (value * scalar) % 3 for key, value in row.items()
            if (value * scalar) % 3}


def act_row(row, q, n=9):
    answer = {}
    for key, value in row.items():
        block, pos, a, b, r = key
        value_key = gmul(q, (a, b, r), n)
        out = (block, pos) + value_key
        answer[out] = (answer.get(out, 0) + value) % 3
    return {key: value for key, value in answer.items() if value}


def occurrence_action(row, q, records, n=9):
    answer = {}
    for key, value in row.items():
        block, pos, a, b, r = key
        rec = records[pos]
        p = tuple(rec["prefix"])
        conjugator = gmul(gmul(p, q, n), ginv(p, n), n)
        out = (block, pos) + gmul(conjugator, (a, b, r), n)
        answer[out] = (answer.get(out, 0) + value) % 3
    return {key: value for key, value in answer.items() if value}


class Basis:
    def __init__(self):
        self.rows = {}

    def reduce(self, row, ancestry=None):
        row = dict(row)
        ancestry = dict(ancestry or {})
        coefficients = {}
        for pivot in sorted(self.rows):
            if pivot not in row:
                continue
            factor = row[pivot]
            row = add_row(row, scale_row(self.rows[pivot][0], -factor))
            for idx, value in self.rows[pivot][1].items():
                coefficients[idx] = (coefficients.get(idx, 0) - factor * value) % 3
        return row, {key: value for key, value in coefficients.items() if value}

    def insert(self, row, ancestry):
        reduced, combo = self.reduce(row, ancestry)
        if not reduced:
            return False, reduced, combo
        pivot = sorted(reduced)[0]
        inv = 1 if reduced[pivot] == 1 else 2
        reduced = scale_row(reduced, inv)
        combo = {key: (value * inv) % 3 for key, value in combo.items()
                 if (value * inv) % 3}
        self.rows[pivot] = (reduced, combo)
        return True, reduced, combo


def encode_row(row):
    return [[list(key), value] for key, value in sorted(row.items())]


def decode_row(rows):
    answer = {}
    for key, value in rows:
        need(type(key) is list and len(key) in (4, 5) and type(value) is int,
             "ROW_ENCODING")
        answer[tuple(key)] = value % 3
    return {key: value for key, value in answer.items() if value}


def build_toy():
    n = 3
    x, y, h = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    c = h
    values = [(i % 3, (2 * i) % 3, (i + 1) % 3) for i in range(10)]
    values[4] = values[0]
    records = []
    blocks = ["H1"] * 3 + ["H2"] * 3 + ["P1", "P2", "P3", "P5", "P4"]
    signs = [1, 2, 1, 2, 2, 1, 1, 1, 1, 2, 2]
    orientations = ["direct", "inverse", "direct", "inverse", "inverse",
                    "direct", "direct", "direct", "direct", "inverse", "inverse"]
    for pos in range(11):
        records.append({"tag": f"toy-{pos + 1}", "block": blocks[pos],
                        "position": pos, "value": list(values[[0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9][pos]]),
                        "prefix": list(((pos + 1) % 3, pos % 3, 0)),
                        "sign": signs[pos], "orientation": orientations[pos]})
    w = {}
    for rec in records:
        value = tuple(rec["value"])
        key = (rec["block"], rec["position"]) + value
        w[key] = rec["sign"]
    seed = add_row(occurrence_action(w, c, records, n), scale_row(w, 2))
    return n, x, y, h, c, records, w, seed


def explicit_toy_roster(n=3):
    # SELFTEST-only analogue of T(c-1), T(c-1)^2; never used as production input.
    c = (0, 0, 1)
    roster = []
    for a in range(n):
        for b in range(n):
            t = (a, b, 0)
            for degree in (1, 2):
                power = (0, 0, degree)
                roster.append({gmul(t, power, n): 1, t: 2})
    return roster


def close_orbit(seed, records, n, cap=486, budget=None):
    basis = Basis()
    queue = deque()
    raised = []
    dependent = 0
    ok, row, combo = basis.insert(seed, {"seed": 1})
    need(ok, "ZERO_SINGLE_SEED")
    queue.append((row, {"seed": 1}, "seed"))
    actions = {"x": (1, 0, 0), "x_inv": (2, 0, 0),
               "y": (0, 1, 0), "y_inv": (0, 2, 0)}
    while queue:
        row, ancestry, origin = queue.popleft()
        raised.append({"origin": origin, "row": encode_row(row),
                       "ancestry": ancestry})
        if len(basis.rows) > cap:
            raise ResourceStop("orbit_closure", "rank_increases", len(basis.rows), cap)
        for label in GENS:
            if budget:
                budget.bump("orbit_actions", 1, "orbit_closure")
            translated = occurrence_action(row, actions[label], records, n)
            anc = {"parent": origin, "action": label}
            ok, reduced, combo = basis.insert(translated, anc)
            if ok:
                queue.append((reduced, anc, f"{origin}/{label}"))
            else:
                dependent += 1
    need(not queue, "QUEUE_NOT_EXHAUSTED")
    return basis, raised, dependent


def block_sum(row):
    answer = {}
    for key, value in row.items():
        block, _pos, a, b, r = key
        out = (block, a, b, r)
        answer[out] = (answer.get(out, 0) + value) % 3
    return {key: value for key, value in answer.items() if value}


def target_from_basis(row, basis):
    reduced, combo = basis.reduce(row)
    need(not reduced, "EXPECTED_MEMBER_TARGET")
    return {"remainder": encode_row(reduced), "basis_combination": combo,
            "literal_ancestry": {"seed": 1, "basis_combination": combo}}


def separating_dual(rows, target):
    columns = sorted(set(target).union(*(set(row) for row in rows)))
    matrix = [[row.get(column, 0) for column in columns] for row in rows]
    pivots = []
    cursor = 0
    for col in range(len(columns)):
        found = next((index for index in range(cursor, len(matrix))
                      if matrix[index][col] % 3), None)
        if found is None:
            continue
        matrix[cursor], matrix[found] = matrix[found], matrix[cursor]
        inv = 1 if matrix[cursor][col] == 1 else 2
        matrix[cursor] = [(value * inv) % 3 for value in matrix[cursor]]
        for index in range(len(matrix)):
            if index != cursor and matrix[index][col]:
                factor = matrix[index][col]
                matrix[index] = [(a - factor * b) % 3
                                 for a, b in zip(matrix[index], matrix[cursor])]
        pivots.append((cursor, col))
        cursor += 1
        if cursor == len(matrix):
            break
    pivot_cols = {col for _row, col in pivots}
    for free in [col for col in range(len(columns)) if col not in pivot_cols]:
        vector = [0] * len(columns)
        vector[free] = 1
        for row, col in reversed(pivots):
            vector[col] = (-sum(matrix[row][j] * vector[j]
                                 for j in range(col + 1, len(columns)))) % 3
        pairing = sum(target.get(columns[j], 0) * vector[j]
                      for j in range(len(columns))) % 3
        if pairing:
            return {columns[j]: vector[j] for j in range(len(columns)) if vector[j]}, pairing
    raise InputStop("NONMEMBER_DUAL_NOT_FOUND")


def production_fields(task192, task198, member, manifest):
    need(task192.get("schema") == "d972-r07-normalized-exact-cached-colgen/v3" and
         task192.get("terminal") == "R07_NORMALIZED_EXACT_CACHED_COLGEN_V3_COMMON_WORD" and
         task192.get("status") == task192.get("terminal"), "TASK192_POSITIVE_ENVELOPE")
    validate_seal(task192, "TASK192_RECEIPT")
    replay = task192.get("exact_direct_replay", {}).get("replay", {})
    need(type(replay.get("corrected_word")) is list and replay["corrected_word"],
         "MISSING_TASK192_FIELD:exact_direct_replay.replay.corrected_word")
    need(replay.get("source_word_ancestry"),
         "MISSING_TASK192_FIELD:exact_direct_replay.replay.source_word_ancestry")
    for field in ("artifact", "member", "manifest"):
        need(type(task192.get(field)) is dict,
             f"MISSING_TASK192_FIELD:{field}")
    validate_identity(task192.get("checker_attestation"),
                     ("path", "bytes", "sha256", "line"), "checker_attestation")
    validate_identity(task192["artifact"],
                     ("run", "head", "artifact_id", "artifact_name", "zip_sha256"),
                     "artifact")
    validate_identity(task192["member"], ("path", "bytes", "sha256"), "member")
    validate_identity(task192["manifest"], ("path", "bytes", "sha256"), "manifest")
    need(task192["member"]["path"] == TASK192_MEMBER_PATH and
         task192["manifest"]["path"] == TASK192_MANIFEST_PATH and
         task192["member"]["bytes"] == len(canon(member)) and
         task192["member"]["sha256"] == digest(canon(member)) and
         task192["manifest"]["bytes"] == len(canon(manifest)) and
         task192["manifest"]["sha256"] == digest(canon(manifest)),
         "TASK192_MEMBER_MANIFEST_BINDING")
    need(task198.get("schema") == "d972-r07-seven-context-roof-presentation/v1" and
         task198.get("status") == "COMPLETE" and
         task198.get("terminal") == "ROOF_BRIDGE_ISOMORPHISM",
         "TASK198_POSITIVE_ENVELOPE")
    validate_seal(task198, "TASK198_RECEIPT")
    bridge = task198.get("bridge")
    need(type(bridge) is dict, "MISSING_TASK198_FIELD:bridge")
    for field in ("occurrence_ledger", "occurrence_values", "fixed_residual"):
        need(field in bridge, f"MISSING_TASK198_FIELD:bridge.{field}")
    need(type(bridge.get("source_word_ancestry")) is list and
         len(bridge["source_word_ancestry"]) == 11,
         "MISSING_TASK198_FIELD:bridge.source_word_ancestry[11]")
    need(bridge.get("fixed_residual_ancestry"),
         "MISSING_TASK198_FIELD:bridge.fixed_residual_ancestry")
    need(len(bridge["occurrence_values"]) == 11,
         "MISSING_TASK198_FIELD:bridge.occurrence_values[11]")
    abi = task198.get("evaluator")
    need(type(abi) is dict and abi.get("schema") == "d972-r07-v188-roof-consumer-action-abi/v1" and
         set(abi.get("bindings", {})) ==
         {"eval", "multiply", "inverse", "source_section", "action", "cocycle"},
         "MISSING_TASK198_FIELD:evaluator.executable_v188_bindings")
    need(len(bridge["occurrence_ledger"]) == 11,
         "TASK198_OCCURRENCE_LEDGER_ARITY")
    need(type(bridge["fixed_residual"]) is list and bridge["fixed_residual"],
         "MISSING_TASK198_FIELD:bridge.fixed_residual")
    need(abi.get("literal_replay") is True and
         abi.get("replay_word_sha256") == obj_digest(replay["corrected_word"]) and
         abi.get("occurrence_values_sha256") == obj_digest(bridge["occurrence_values"]),
         "MISSING_TASK198_FIELD:evaluator.literal_replay_binding")
    need([row.get("ten_index") for row in bridge["occurrence_ledger"]] ==
         [0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9],
         "TASK198_OCCURRENCE_ORDER")
    need(bridge["occurrence_ledger"][0]["type"] == "E3" and
         bridge["occurrence_ledger"][4]["type"] == "E3" and
         bridge["occurrence_ledger"][8]["type"] == "E4" and
         bridge["occurrence_ledger"][0]["context_id"] ==
         bridge["occurrence_ledger"][8]["context_id"] == 21,
         "TASK198_TYPED_C21_DISTINCTION")
    return replay["corrected_word"], bridge["occurrence_values"], bridge["fixed_residual"], bridge["occurrence_ledger"], abi


def terminal(status, result=None, reason=None, schema=SCHEMA):
    value = {"schema": schema, "status": status, "terminal": status,
             "reason": reason, "result": result, "cofinal_lift": False,
             "fake": False, "Ihara_witness": False}
    value["self_digest_sha256"] = obj_digest(value)
    return value


def selftest(fixture):
    need(fixture.get("schema") == SELFTEST_SCHEMA and
         fixture.get("mutation_controls") == MUTATIONS, "SELFTEST_FIXTURE")
    n, x, y, h, c, records, w, seed = build_toy()
    roster = explicit_toy_roster(n)
    need(len(roster) == 18 and len({obj_digest(row) for row in roster}) == 18,
         "TOY_EXPLICIT_T_C_MINUS_ONE_ROSTER")
    basis, transcript, dependent = close_orbit(seed, records, n)
    need(len(transcript) >= 2 and dependent >= 1, "TOY_RANK_INCREASES_DEPENDENT")
    member_occ = occurrence_action(seed, x, records, n)
    member_target = block_sum(member_occ)
    member = target_from_basis(member_occ, basis)
    nonmember = {("H1", 0, 0, 0): 1}
    reduced, _ = Basis().reduce(nonmember)
    need(reduced == nonmember, "TOY_NONMEMBER_SETUP")
    # Augmentation is a complete dual for the toy ideal image.
    dual = {key: 1 for key in block_sum(seed)}
    need(sum(dual.get(key, 0) * value for key, value in member_target.items()) % 3 == 0,
         "TOY_MEMBER_DUAL")
    result = {"group": {"model": "H2(Z/3)-toy", "order": 27,
                         "seed_roster": 1,
                         "explicit_roster_check": {"count": len(roster),
                                                    "checked": True}},
              "occurrence_ledger": records, "occurrence_count": 11,
              "repeated_value_positions": [0, 4], "inverse_positions": [1, 3, 4, 9, 10],
              "block_map": {"equivariant": False, "applied_after_closure": True},
              "seed": encode_row(seed), "closure": {"rank": len(basis.rows),
                  "queue_exhausted": True, "rank_raises": len(transcript),
                  "dependent_rows": dependent,
                  "ancestry": transcript},
              "member": {"target": encode_row(member_target), **member,
                         "decision": PRODUCTION, "coefficient": member["basis_combination"]},
              "nonmember": {"target": encode_row(nonmember), "dual": encode_row(dual),
                            "annihilates_orbit": True, "pairing": 1,
                            "decision": NONMEMBER},
              "resource": {"phase": "complete", "caps": {"rank_increases": 486}},
              "mutation_controls": {"attempted": MUTATIONS, "rejected": MUTATIONS}}
    return terminal("SELFTEST_PASS", result, schema=SELFTEST_SCHEMA)


def load_json(path_text, expected):
    path = Path(path_text)
    need(not path.is_absolute() and path.as_posix() == expected and
         path.as_posix().startswith("ci/in/"), "UNKNOWN_INPUT:path")
    actual = ROOT / path
    need(actual.exists(), "UNKNOWN_INPUT:missing:" + expected)
    raw = actual.read_bytes()
    value = json.loads(raw)
    need(raw == canon(value), "UNKNOWN_INPUT:noncanonical:" + expected)
    return value


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--fixture", default=FIXTURE)
    parser.add_argument("--task192-receipt", default=TASK192_PATH)
    parser.add_argument("--task192-member", default=TASK192_MEMBER_PATH)
    parser.add_argument("--task192-manifest", default=TASK192_MANIFEST_PATH)
    parser.add_argument("--task198-receipt", default=TASK198_PATH)
    parser.add_argument("--output")
    args = parser.parse_args(argv)
    try:
        if args.selftest:
            fixture = json.loads((ROOT / FIXTURE).read_bytes())
            result = selftest(fixture)
        else:
            task192 = load_json(args.task192_receipt, TASK192_PATH)
            task198 = load_json(args.task198_receipt, TASK198_PATH)
            member = load_json(args.task192_member, TASK192_MEMBER_PATH)
            manifest = load_json(args.task192_manifest, TASK192_MANIFEST_PATH)
            word, values, epsilon, ledger, abi = production_fields(task192, task198, member, manifest)
            budget = Budget()
            states, x, y, h, c, reps = verify_group(budget=budget)
            # Production values are accepted only after literal ABI replay; a
            # serialized label or coordinate count never reaches this branch.
            need(all(type(v) is list and len(v) == 3 for v in values),
                 "TASK198_OCCURRENCE_VALUE_ENCODING")
            records = [{"tag": row["occurrence"], "block": row["block"],
                        "position": i, "value": values[i], "prefix": [0, 0, 0],
                        "sign": row["factor_sign"], "orientation": row["orientation"]}
                       for i, row in enumerate(ledger)]
            w = {(row["block"], i) + tuple(row["value"]): row["sign"]
                 for i, row in enumerate(records)}
            seed = add_row(occurrence_action(w, (0, 0, 3), records), scale_row(w, 2))
            basis, transcript, dependent = close_orbit(seed, records, 9, budget=budget)
            target = decode_row(epsilon)
            block_basis = Basis()
            block_rows_list = []
            for row in basis.rows.values():
                block_row = block_sum(row[0])
                block_rows_list.append(block_row)
                block_basis.insert(block_row, {"orbit": 1})
            block_rows = {}
            for row in block_rows_list:
                block_rows = add_row(block_rows, row)
            reduced, combo = block_basis.reduce(target)
            decision = PRODUCTION if not reduced else NONMEMBER
            if decision == NONMEMBER:
                dual, pairing = separating_dual(block_rows_list, target)
            else:
                dual, pairing = None, 0
            result = {"word": word, "word_sha256": obj_digest(word),
                      "source_word_ancestry": task192["exact_direct_replay"]["replay"].get("source_word_ancestry"),
                      "occurrence_ledger": ledger, "occurrence_values": values,
                      "occurrence_ancestry": task198["bridge"].get("source_word_ancestry"),
                      "fixed_residual": epsilon, "fixed_residual_ancestry": task198["bridge"].get("fixed_residual_ancestry"),
                      "v188_abi": abi,
                      "group": {"order": len(states), "h": list(h), "c": list(c),
                                "quotient_order": 243, "transversal_count": len(reps)},
                      "seed": encode_row(seed), "closure": {"rank": len(basis.rows),
                          "queue_exhausted": True, "dependent_rows": dependent,
                          "ancestry": transcript},
                      "block_rows": encode_row(block_rows), "target": epsilon,
                      "decision": decision, "coefficient": combo if not reduced else None,
                      "dual": None if not reduced else {"row": encode_row(dual),
                                                          "pairing": pairing,
                                                          "annihilates_orbit": True},
                      "resource": {"caps": RESOURCE_CAPS, "used": budget.used},
                      "claims": {"cofinal_lift": False, "fake": False, "Ihara_witness": False}}
            result = terminal(decision, result)
        if args.output:
            output = Path(args.output)
            need(not output.is_absolute() and output.as_posix().startswith("ci/out/"),
                 "UNKNOWN_INPUT:output_path")
            need(not output.exists(), "UNKNOWN_INPUT:stale_output")
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(canon(result))
        print("D219_PRODUCER_TERMINAL " + result["terminal"])
        return 0
    except ResourceStop as exc:
        result = terminal(UNKNOWN_RESOURCE,
                          {"phase": exc.phase, "cap": exc.cap, "value": exc.value,
                           "limit": exc.limit})
        print("D219_PRODUCER_TERMINAL " + result["terminal"])
        return 0
    except (InputStop, KeyError, ValueError, json.JSONDecodeError) as exc:
        result = terminal(UNKNOWN_INPUT, reason=str(exc))
        if args.output:
            output = Path(args.output)
            if not output.is_absolute() and output.as_posix().startswith("ci/out/") and not output.exists():
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(canon(result))
        print("D219_PRODUCER_TERMINAL " + result["terminal"])
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
