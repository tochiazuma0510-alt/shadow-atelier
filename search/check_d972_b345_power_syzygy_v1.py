#!/usr/bin/env python3
"""Independent checker for d972_b345_power_syzygy_v1.py receipts.

No producer module is imported.  Cofaces are reconstructed using an
independent vertex-expansion routine and K(5) is reconstructed as the set of
hexagon triangulations rather than by the producer's binary-tree recursion.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import itertools
import json
from pathlib import Path
from typing import Any, Callable, Sequence


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-b345-power-syzygy/v1"
PHASE_A_TOKEN = "B345_UNTWISTED_SPLIT_EXACT"
MISSING_TOKEN = "B345_MISSING_TYPED_INPUT"

PRIMARY_LOCAL = (
    (
        "papers/2008.00066-what-are-gt-shadows.pdf",
        "c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33",
    ),
    (
        "C:/Users/81905/Desktop/文献リスト/Homotopy of Operads and Grothendieck-Teichmuller Groups_ Part 1.pdf",
        "bd286ab54e4d0f04bb66636c79c1045dcadf7d8d755e13784377db150abefb54",
    ),
)
PRIMARY_REMOTE = {
    "https://arxiv.org/pdf/0904.0783": "7915663480a7ef4ba87c6a6ebf739235b427d49d24ff9d3794b4d13ebd39e6ae",
    "https://arxiv.org/pdf/0909.4639": "eb02498dbbbe8ba3f1bce7682cbc6cca19fcb483882bec21d0617cb86d6a17c1",
}

E3 = ((1, 2), (2, 3), (1, 3))
E4 = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))
E5 = (
    (1, 2), (1, 3), (1, 4), (1, 5), (2, 3),
    (2, 4), (2, 5), (3, 4), (3, 5), (4, 5),
)
MISSING_TYPED_INPUTS = [
    "concrete_matched_PB3_PB4_PB5_q_level_manifest_with_finite_tables",
    "six_descended_PB4_to_PB5_cofaces_at_that_same_q_level",
    "actual_elementary_F3_chief_basis_and_base_group_action",
    "typed_PB5_section_base_words_and_prefix_conjugation_matrices",
    "six_pentagon_and_three_bifunctoriality_square_Fox_syzygy_cells",
    "actual_F3_admissible_correction_subspace_after_all_side_gates",
    "authenticated_coset_S3_action_on_the_same_complex_with_equivariance",
    "actual_obstruction_beta_and_comparison_to_the_T29_relative_sign_quotient",
]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            block = stream.read(131072)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def resolve(path_text: str) -> Path:
    p = Path(path_text)
    return p if p.is_absolute() else ROOT / p


def identity(n: int) -> list[list[int]]:
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def multiply(a: Sequence[Sequence[int]], b: Sequence[Sequence[int]]) -> list[list[int]]:
    require(not a or len(a[0]) == len(b), "matrix shape")
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
        for i in range(len(a))
    ] if a and b else []


def columns(matrix: Sequence[Sequence[int]]) -> list[list[int]]:
    return [list(col) for col in zip(*matrix)] if matrix else []


def edge_name(edge: tuple[int, int]) -> str:
    return f"e{edge[0]}{edge[1]}"


def expanded_vertices(vertex: int, split: int) -> list[int]:
    if vertex < split:
        return [vertex]
    if vertex == split:
        return [split, split + 1]
    return [vertex + 1]


def independent_coface(r: int, slot: int, edge: tuple[int, int]) -> dict[tuple[int, int], int]:
    if slot == 0:
        return {(edge[0] + 1, edge[1] + 1): 1}
    if slot == r + 1:
        return {edge: 1}
    result: dict[tuple[int, int], int] = {}
    for a, b in itertools.product(expanded_vertices(edge[0], slot), expanded_vertices(edge[1], slot)):
        key = tuple(sorted((a, b)))
        require(key[0] != key[1], "duplicated edge collapsed")
        result[key] = result.get(key, 0) + 1
    return result


def independent_complex(
    r: int,
    source: Sequence[tuple[int, int]],
    target: Sequence[tuple[int, int]],
) -> tuple[list[list[int]], list[dict[str, Any]]]:
    target_index = {edge: i for i, edge in enumerate(target)}
    total = [[0] * len(source) for _ in target]
    receipt = []
    for slot in range(r + 2):
        sign = (-1) ** slot
        cols = []
        for j, edge in enumerate(source):
            image = independent_coface(r, slot, edge)
            cols.append({edge_name(k): v for k, v in sorted(image.items())})
            for out, coefficient in image.items():
                total[target_index[out]][j] += sign * coefficient
        kind = "left_endpoint" if slot == 0 else (
            "right_endpoint" if slot == r + 1 else f"duplicate_strand_{slot}"
        )
        receipt.append({"slot": slot, "sign": sign, "kind": kind, "columns": cols})
    return total, receipt


def row_reduce_mod(rows: Sequence[Sequence[int]], prime: int) -> tuple[list[list[int]], list[int]]:
    a = [[value % prime for value in row] for row in rows]
    if not a:
        return [], []
    pivot_columns: list[int] = []
    current = 0
    for col in range(len(a[0])):
        pivot = None
        for row in range(current, len(a)):
            if a[row][col] % prime:
                pivot = row
                break
        if pivot is None:
            continue
        a[current], a[pivot] = a[pivot], a[current]
        inverse = pow(a[current][col], prime - 2, prime)
        a[current] = [(inverse * value) % prime for value in a[current]]
        for row in range(len(a)):
            if row != current and a[row][col] % prime:
                coefficient = a[row][col] % prime
                a[row] = [
                    (x - coefficient * y) % prime
                    for x, y in zip(a[row], a[current])
                ]
        pivot_columns.append(col)
        current += 1
        if current == len(a):
            break
    return a, pivot_columns


def span_normal_form(vectors: Sequence[Sequence[int]], prime: int) -> list[list[int]]:
    if not vectors:
        return []
    reduced, _ = row_reduce_mod(vectors, prime)
    return [row for row in reduced if any(value % prime for value in row)]


def kernel_mod(matrix: Sequence[Sequence[int]], prime: int) -> list[list[int]]:
    reduced, pivots = row_reduce_mod(matrix, prime)
    width = len(matrix[0])
    free = [column for column in range(width) if column not in pivots]
    answer = []
    for free_column in free:
        vector = [0] * width
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row][free_column] % prime
        answer.append(vector)
    return answer


def operation_replay(matrix: Sequence[Sequence[int]], certificate: dict[str, Any]) -> None:
    work = [list(row) for row in matrix]
    left = identity(len(work))
    right = identity(len(work[0]))

    def row_swap(a: list[list[int]], i: int, j: int) -> None:
        a[i], a[j] = a[j], a[i]

    def col_swap(a: list[list[int]], i: int, j: int) -> None:
        for row in a:
            row[i], row[j] = row[j], row[i]

    def row_add(a: list[list[int]], target: int, source: int, multiple: int) -> None:
        a[target] = [x + multiple * y for x, y in zip(a[target], a[source])]

    def col_add(a: list[list[int]], target: int, source: int, multiple: int) -> None:
        for row in a:
            row[target] += multiple * row[source]

    for op in certificate.get("operations", []):
        kind = op.get("kind")
        if kind == "row_swap":
            row_swap(work, op["i"], op["j"])
            row_swap(left, op["i"], op["j"])
        elif kind == "col_swap":
            col_swap(work, op["i"], op["j"])
            col_swap(right, op["i"], op["j"])
        elif kind == "row_scale":
            require(op.get("scale") == -1, "non-unimodular row scale")
            row = op["row"]
            work[row] = [-x for x in work[row]]
            left[row] = [-x for x in left[row]]
        elif kind == "row_add":
            require(isinstance(op.get("multiple"), int), "row multiple type")
            row_add(work, op["target"], op["source"], op["multiple"])
            row_add(left, op["target"], op["source"], op["multiple"])
        elif kind == "col_add":
            require(isinstance(op.get("multiple"), int), "column multiple type")
            col_add(work, op["target"], op["source"], op["multiple"])
            col_add(right, op["target"], op["source"], op["multiple"])
        else:
            raise AssertionError(f"unknown Smith operation {kind!r}")
    require(work == certificate.get("reduced"), "Smith reduced matrix drift")
    require(left == certificate.get("left_unimodular"), "Smith left certificate drift")
    require(right == certificate.get("right_unimodular"), "Smith right certificate drift")
    require(multiply(multiply(left, matrix), right) == work, "Smith multiplication replay")
    rank = certificate.get("rank")
    expected = [
        [int(i == j and i < rank) for j in range(len(work[0]))]
        for i in range(len(work))
    ]
    require(work == expected, "Smith diagonal shape")
    require(certificate.get("unimodular_by_elementary_operations") is True, "unimodular flag")


def parse_tree(text: str, cursor: int = 0) -> tuple[Any, int]:
    if text[cursor].isdigit():
        return int(text[cursor]), cursor + 1
    require(text[cursor] == "(", "parenthesization opening")
    left, cursor = parse_tree(text, cursor + 1)
    right, cursor = parse_tree(text, cursor)
    require(text[cursor] == ")", "parenthesization closing")
    return (left, right), cursor + 1


def leaves(tree: Any) -> list[int]:
    return [tree] if isinstance(tree, int) else leaves(tree[0]) + leaves(tree[1])


def parsed_diagonals(tree: Any, is_root: bool = True) -> set[tuple[int, int]]:
    if isinstance(tree, int):
        return set()
    result = parsed_diagonals(tree[0], False) | parsed_diagonals(tree[1], False)
    if not is_root:
        items = leaves(tree)
        result.add((min(items) - 1, max(items)))
    return result


def crossing(first: tuple[int, int], second: tuple[int, int]) -> bool:
    a, b = first
    c, d = second
    return (a < c < b < d) or (c < a < d < b)


def hexagon_triangulations() -> tuple[list[tuple[int, int]], list[frozenset[tuple[int, int]]]]:
    diagonals = [
        (a, b)
        for a in range(6)
        for b in range(a + 1, 6)
        if b - a not in (1, 5)
    ]
    require(len(diagonals) == 9, "hexagon diagonal universe")
    triangulations = [
        frozenset(choice)
        for choice in itertools.combinations(diagonals, 3)
        if all(not crossing(x, y) for x, y in itertools.combinations(choice, 2))
    ]
    require(len(triangulations) == 14, "hexagon triangulation count")
    return diagonals, triangulations


def cycle_edge_sign(cycle: Sequence[int], edge: tuple[int, int]) -> int:
    for index, first in enumerate(cycle):
        second = cycle[(index + 1) % len(cycle)]
        if {first, second} == set(edge):
            return 1 if (first, second) == edge else -1
    return 0


def validate_assoc(assoc: dict[str, Any]) -> None:
    diagonals, triangulations = hexagon_triangulations()
    vertices = assoc.get("vertices")
    require(isinstance(vertices, list) and len(vertices) == 14, "K5 vertex receipt")
    receipt_sets = []
    for index, row in enumerate(vertices):
        require(row.get("index") == index, "K5 vertex index")
        tree, end = parse_tree(row.get("parenthesization", ""))
        require(end == len(row["parenthesization"]) and leaves(tree) == [1, 2, 3, 4, 5], "tree parse")
        ds = frozenset(tuple(x) for x in row.get("diagonals", []))
        require(ds == parsed_diagonals(tree), "tree/diagonal comparison")
        receipt_sets.append(ds)
    require(set(receipt_sets) == set(triangulations), "independent triangulation comparison")
    edges = {
        (i, j)
        for i in range(14)
        for j in range(i + 1, 14)
        if len(receipt_sets[i] & receipt_sets[j]) == 2
    }
    require(len(edges) == 21, "independent K5 edge count")
    require(assoc.get("rotation_edges") == [list(edge) for edge in sorted(edges)], "rotation graph drift")
    faces = assoc.get("faces")
    require(isinstance(faces, list) and len(faces) == 9, "K5 face receipt")
    face_by_diagonal = {tuple(face.get("diagonal", [])): face for face in faces}
    require(set(face_by_diagonal) == set(diagonals), "K5 facet labels")
    totals = {edge: 0 for edge in edges}
    counts = {"pentagon": 0, "square": 0}
    edge_face_count = {edge: 0 for edge in edges}
    for diagonal in diagonals:
        face = face_by_diagonal[diagonal]
        expected_vertices = [i for i, ds in enumerate(receipt_sets) if diagonal in ds]
        require(face.get("vertices") == expected_vertices, "facet vertex set")
        expected_kind = "square" if len(expected_vertices) == 4 else "pentagon"
        require(face.get("kind") == expected_kind, "facet kind")
        counts[expected_kind] += 1
        canonical = face.get("canonical_cycle")
        oriented = face.get("oriented_cycle")
        require(
            sorted(canonical) == expected_vertices and sorted(oriented) == expected_vertices,
            "facet cycle vertices",
        )
        for cycle in (canonical, oriented):
            require(
                all((min(cycle[i], cycle[(i + 1) % len(cycle)]), max(cycle[i], cycle[(i + 1) % len(cycle)])) in edges for i in range(len(cycle))),
                "facet cycle edge",
            )
        vertex_boundary = [0] * 14
        for edge in edges:
            sign = cycle_edge_sign(oriented, edge)
            if sign:
                edge_face_count[edge] += 1
                totals[edge] += sign
                vertex_boundary[edge[0]] -= sign
                vertex_boundary[edge[1]] += sign
        require(not any(vertex_boundary), "independent d1*d2")
        require(face.get("boundary_of_boundary_zero") is True, "face cancellation flag")
    require(counts == {"pentagon": 6, "square": 3}, "K5 face counts")
    require(all(count == 2 for count in edge_face_count.values()), "two facets per edge")
    require(not any(totals.values()), "oriented K5 boundary cancellation")
    require(assoc.get("face_counts") == counts, "face-count receipt")
    require(assoc.get("three_square_cells_are_explicit") is True, "square cells omitted")
    require(assoc.get("oriented_three_cell_boundary_cancels") is True, "K5 cancellation receipt")


def marker_evidence(path_text: str, markers: Sequence[str]) -> dict[str, Any]:
    path = resolve(path_text)
    require(path.is_file(), f"missing evidence {path_text}")
    content = path.read_text(encoding="utf-8").splitlines()
    rows = []
    for marker in markers:
        locations = [i + 1 for i, line in enumerate(content) if marker in line]
        require(locations, f"evidence marker missing: {path_text}:{marker}")
        rows.append({"marker": marker, "first_line": locations[0], "occurrences": len(locations)})
    return {"path": path_text.replace("\\", "/"), "sha256": digest(path), "markers": rows}


def json_fields(path_text: str, schema: str, fields: Sequence[str]) -> dict[str, Any]:
    path = resolve(path_text)
    obj = json.loads(path.read_text(encoding="utf-8"))
    require(obj.get("schema") == schema, "evidence schema")
    found = {}
    for dotted in fields:
        value: Any = obj
        for component in dotted.split("."):
            require(isinstance(value, dict) and component in value, f"field missing: {dotted}")
            value = value[component]
        found[dotted] = value
    return {"path": path_text.replace("\\", "/"), "sha256": digest(path), "fields": found}


def independent_inventory() -> dict[str, Any]:
    files = {
        "T29_T30": marker_evidence("docs/対話帳.md", ("## T-29(", "## T-30(", "actual twisted 3-primary sign exactness: FINITE TYPED TEST NOT YET RUN")),
        "power_tower_audit": marker_evidence("sol/luna_reply_157i_power_tower_audit.md", ("Nikolov--Segal", "(P_4(q))_PB3 = P_3(q)", "overline(M) intersection P_3(q)")),
        "chief_contract": marker_evidence("sol/luna_reply_157cp_c5_surgery_torsor_chief.md", ("D_A18 : C -> Q_A18", "beta(q) in Q_A18", "schema d972-b4-c5-chief/v1")),
        "B5_audit": marker_evidence("sol/luna_reply_157cr_b5_kernel_surgery.md", ("E3,E4,E5", "Typed B5 horn-surgery lemma", "D_K5 = 0")),
        "axis_selector": marker_evidence("sol/luna_reply_157co_axis_chief_selector.md", ("A concrete abstract countermodel is the sign module", "There is no frozen production receipt", "complete literal A.18 obstruction/correction complex")),
        "index3_transfer": marker_evidence("sol/luna_reply_157z_index3_transfer.md", ("C^3_{\\rm syzygy}", "p=3", "typed comparison")),
        "fixed_class": marker_evidence("sol/luna_reply_157w_fixed_obstruction_class.md", ("Fox/Jacobian d1", "a genuine d2", "fixed obstruction class for the current D972 shadows: UNKNOWN")),
        "literal_producer": marker_evidence("search/d972_b4_literal_row18_stage_v2.g", ("schema:=\"d972-b4-literal-row18-stage/v1\"", "coface_count:=5", "chief_dimensions:=[24]", "correction_count:=64")),
        "literal_checker": marker_evidence("search/check_d972_b4_literal_row18_stage_v2.py", ("literal 18+5*28 A.18 transport", "chief_dimensions", "power_inputs=((1,root")),
        "phase2b_finite_group": json_fields("search/certs/d972_phase2b_nonsplit_v1_20260813.json", "d972_phase2b_nonsplit/v1", ("G3_receipt.source_pure_quotient", "G3_receipt.source_pure_quotient_order", "G3_receipt.E_perfect", "G3_receipt.G9_solvable")),
        "roof_universe": json_fields("search/certs/d972_b4_word_key_artifact_v1_20260816.json", "d972-b4-word-key-artifact/v1", ("count", "source_target_key_digest", "frozen_tuple_sha256")),
        "packageGT_formulas": marker_evidence("thirdparty/packageGT/extracted/PackageGT/PaB.py", ("def fi1_23_4", "def fi123", "def fi234", "def penta", "def conjBySig1")),
        "auxiliary_Burau": marker_evidence("sol/luna_reply_153_b5_burau_fiber.md", ("supports `q=3` and `q=4`", "the five literal A.18 pairs", "all-pass remains `UNKNOWN`")),
    }
    rows = [
        ("B1_matched_q_level_groups", "PARTIAL_NOT_TYPED", ["power_tower_audit", "phase2b_finite_group", "literal_producer"], "The abstract pure profinite power tower is sound and one PB3/PB4 finite replay exists, but the replay is not a concrete common Pi_r[q] manifest and has no PB5 table.", [MISSING_TYPED_INPUTS[0]]),
        ("B2_descended_cofaces", "PARTIAL_FIVE_ONLY", ["literal_producer", "literal_checker", "packageGT_formulas"], "Five literal PB3-to-PB4 A.18 maps are reconstructed and replayed; no six PB4-to-PB5 maps on the same finite quotient are present.", [MISSING_TYPED_INPUTS[1]]),
        ("B3_actual_F3_chief_module", "MISSING", ["literal_producer", "axis_selector"], "The current authenticated chief is C2^24. The F3 sign object in 157co is an abstract countermodel, not an actual row18 chief basis/action.", [MISSING_TYPED_INPUTS[2]]),
        ("B4_Fox_basepoint_transport", "PARTIAL_PB4_ONLY", ["literal_producer", "literal_checker", "fixed_class"], "The row18 word and direct PB4 finite evaluations exist, but the PB5 section and all prefix-conjugation matrices for a typed Fox derivative do not.", [MISSING_TYPED_INPUTS[3]]),
        ("B5_relation_and_syzygy_cells", "PARTIAL_RELATIONS_NO_ARITY5_SYZYGY", ["chief_contract", "literal_producer", "B5_audit", "fixed_class"], "Two hexagons and the literal PB4 pentagon are evaluated, while the six transported arity-five pentagons and three square cells are absent.", [MISSING_TYPED_INPUTS[4]]),
        ("B6_admissible_correction_space", "PARTIAL_WRONG_CHARACTERISTIC_AND_COMPLEX", ["literal_producer", "literal_checker", "chief_contract"], "A 64-element C2 correction slice with side gates is exact for powers a=1,2, but it is not the F3 C_adm for a PB3/PB4/PB5 chief complex.", [MISSING_TYPED_INPUTS[5]]),
        ("B7_coset_action_on_same_complex", "MISSING_TYPED_COMPARISON", ["T29_T30", "axis_selector", "index3_transfer", "fixed_class"], "The roof coset S3 action is derived abstractly, but no matrices act on the same PB3/PB4/PB5 cells and no equivariance certificate exists; strand S3 is not substituted.", [MISSING_TYPED_INPUTS[6]]),
        ("B8_beta_and_relative_sign_comparison", "MISSING", ["T29_T30", "chief_contract", "axis_selector"], "Base residual masks and an abstract sign countermodel exist, but no actual F3 beta or map to typed ker(d2)/im(d1) is authenticated.", [MISSING_TYPED_INPUTS[7]]),
    ]
    table = [
        {"id": i, "status": s, "evidence": e, "derivation": d, "missing": m}
        for i, s, e, d, m in rows
    ]
    return {"files": files, "availability_table": table, "all_required_inputs_present": False}


def validate_sources(report: dict[str, Any]) -> None:
    sources = report.get("sources", {})
    local_rows = {row.get("path"): row for row in sources.get("primary_local", [])}
    for path_text, expected in PRIMARY_LOCAL:
        path = resolve(path_text)
        require(path.is_file(), "local primary missing")
        actual = digest(path)
        require(actual == expected, "local primary hash")
        row = local_rows.get(path_text)
        require(row and row.get("sha256") == expected and row.get("actual_sha256") == expected and row.get("image_checked") is True, "local primary receipt")
    remote_rows = {row.get("url"): row for row in sources.get("primary_remote_audited", [])}
    for url, expected in PRIMARY_REMOTE.items():
        require(remote_rows.get(url, {}).get("sha256") == expected and remote_rows[url].get("image_checked") is True, "remote primary receipt")
    source_files = sources.get("source_files", {})
    for path_text in ("search/d972_b345_power_syzygy_v1.py", "search/check_d972_b345_power_syzygy_v1.py"):
        require(source_files.get(path_text) == digest(resolve(path_text)), "source file hash")


def validate_phase_a(phase: dict[str, Any]) -> None:
    require(phase.get("token") == PHASE_A_TOKEN, "Phase A token")
    d3, maps3 = independent_complex(3, E3, E4)
    d4, maps4 = independent_complex(4, E4, E5)
    require(phase.get("D3") == d3 and phase.get("D4") == d4, "independent coface matrices")
    require(phase.get("PB3_to_PB4_cofaces") == maps3, "five-coface reconstruction")
    require(phase.get("PB4_to_PB5_cofaces") == maps4, "six-coface reconstruction")
    require(multiply(d4, d3) == [[0] * 3 for _ in range(10)] and phase.get("D4_D3_zero") is True, "D4D3")
    integer = phase.get("integer_certificate", {})
    operation_replay(d3, integer.get("D3_unit_smith", {}))
    operation_replay(d4, integer.get("D4_unit_smith", {}))
    image = integer.get("image_D3_basis")
    kernel = integer.get("kernel_D4_basis")
    require(image == kernel == [
        [1, 0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 1],
    ], "integral image/kernel basis")
    preimage = integer.get("preimage", {})
    preimages = preimage.get("matrix_columns")
    require(preimages == [[1, 0, 0], [0, 0, -1], [0, 1, 0]], "preimage columns")
    for v, p in zip(kernel, preimages):
        require(multiply(d4, [[x] for x in v]) == [[0] for _ in range(10)], "integral kernel replay")
        require(multiply(d3, [[x] for x in p]) == [[x] for x in v], "integral preimage replay")
    require(integer.get("split_exact") is True, "integral split flag")
    f3 = phase.get("F3_certificate", {})
    image_f3 = span_normal_form(columns(d3), 3)
    kernel_f3 = span_normal_form(kernel_mod(d4, 3), 3)
    require(image_f3 == kernel_f3, "independent F3 exactness")
    require(f3.get("prime") == 3 and f3.get("rank_D3") == f3.get("rank_D4") == 3, "F3 ranks")
    require(f3.get("image_D3_rref") == image_f3 and f3.get("kernel_D4_rref") == kernel_f3 and f3.get("split_exact") is True, "F3 receipt")
    validate_assoc(phase.get("associahedron_K5", {}))


def validate_report(report: dict[str, Any]) -> None:
    require(report.get("schema") == SCHEMA, "schema")
    validate_sources(report)
    fixed = report.get("fixed_checkpoints", {})
    require(all(fixed.get(key) is True for key in (
        "T29_T30_fixed",
        "full_non_gentle_B4_target",
        "strict_PB5_deletion_kernel_not_an_allowed_PB3_correction",
        "coset_S3_not_identified_with_strand_relabelling_S3",
    )), "fixed checkpoint drift")
    tower = report.get("power_tower", {})
    require(tower.get("definitions", {}).get("r_values") == [3, 4, 5], "power tower arities")
    require(tower.get("openness", {}).get("proved") is True, "power openness")
    require(tower.get("characteristic", {}).get("proved") is True, "power characteristic")
    require(tower.get("map_compatibility", {}).get("proved") is True, "power map compatibility")
    require(tower.get("endpoint_preimage_equality", {}).get("proved") is True, "endpoint equality")
    axes = report.get("power_axes", {})
    require(axes.get("q", {}).get("not_roof_power") is True, "q/a conflation")
    require(axes.get("a_mod_9", {}).get("arithmetic_outside_residues") == [1, 2, 4, 5, 7, 8], "outside residues")
    require(axes.get("a_mod_9", {}).get("existing_exact_slice") == [1, 2], "existing power slice")
    validate_phase_a(report.get("phase_a", {}))
    require(report.get("phase_b") == independent_inventory(), "independent Phase B inventory")
    phase_c = report.get("phase_c", {})
    require(phase_c.get("executed") is False and phase_c.get("reason") == MISSING_TOKEN, "Phase C fail closed")
    require(phase_c.get("missing_typed_inputs") == MISSING_TYPED_INPUTS, "missing input list")
    require(phase_c.get("universal_H1_tensor_substitution_used") is False and phase_c.get("sign_class_decided") is False, "untyped promotion")
    next_step = report.get("constructive_next_step", {})
    require(next_step.get("minimal_q_candidate") == 3, "minimal q candidate")
    require(next_step.get("auto_generable_from_existing_row18") and next_step.get("new_construction_required"), "constructive next-step split")
    require(next_step.get("required_payload") == MISSING_TYPED_INPUTS, "next-step payload")
    require(report.get("phase_a_token") == PHASE_A_TOKEN and report.get("terminal") == MISSING_TOKEN, "terminal")


def expect_assertion(action: Callable[[], None], label: str) -> None:
    try:
        action()
    except AssertionError:
        return
    raise AssertionError(f"negative selftest accepted: {label}")


def self_test(report: dict[str, Any]) -> None:
    bad_matrix = copy.deepcopy(report["phase_a"])
    bad_matrix["D3"][1][0] += 1
    expect_assertion(lambda: validate_phase_a(bad_matrix), "D3 mutation")
    bad_faces = copy.deepcopy(report["phase_a"])
    bad_faces["associahedron_K5"]["faces"] = [
        face for face in bad_faces["associahedron_K5"]["faces"] if face["kind"] != "square"
    ]
    expect_assertion(lambda: validate_phase_a(bad_faces), "three square omission")
    bad_terminal = copy.deepcopy(report)
    bad_terminal["phase_c"]["missing_typed_inputs"] = []
    expect_assertion(lambda: validate_report(bad_terminal), "bad terminal with missing inputs removed")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    report = json.loads(args.receipt.read_text(encoding="utf-8"))
    require(isinstance(report, dict), "receipt root")
    validate_report(report)
    if args.self_test:
        self_test(report)
    print("D972_B345_POWER_SYZYGY_V1_CHECK_PASS")
    print(report["phase_a_token"])
    print(report["terminal"])


if __name__ == "__main__":
    main()
