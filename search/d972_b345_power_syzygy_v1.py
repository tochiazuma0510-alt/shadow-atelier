#!/usr/bin/env python3
"""Exact untwisted B3/B4/B5 coface certificate and typed-input audit.

This producer is deliberately finite and lightweight.  It reconstructs the
universal H1 coface complex from endpoint insertion / strand duplication,
builds the arity-five associahedron from binary trees, and inventories the
actual frozen row-18 data.  It never substitutes the untwisted tensor complex
for a missing typed Fox/chief complex.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
from typing import Any, Iterable, Sequence


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-b345-power-syzygy/v1"
PHASE_A_TOKEN = "B345_UNTWISTED_SPLIT_EXACT"
MISSING_TOKEN = "B345_MISSING_TYPED_INPUT"

PRIMARY_LOCAL = (
    {
        "path": "papers/2008.00066-what-are-gt-shadows.pdf",
        "sha256": "c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33",
        "pages": "printed 47-49 (PDF 47-49)",
        "role": "A.13-A.19, Theorem A.1, and the five PB3-to-PB4 cofaces",
    },
    {
        "path": "C:/Users/81905/Desktop/文献リスト/Homotopy of Operads and Grothendieck-Teichmuller Groups_ Part 1.pdf",
        "sha256": "bd286ab54e4d0f04bb66636c79c1045dcadf7d8d755e13784377db150abefb54",
        "pages": "printed 205-206 (PDF 252-253), Figure 6.3",
        "role": "arity-five associahedron: six pentagons and three bifunctoriality squares",
    },
)

PRIMARY_REMOTE = (
    {
        "url": "https://arxiv.org/pdf/0904.0783",
        "sha256": "7915663480a7ef4ba87c6a6ebf739235b427d49d24ff9d3794b4d13ebd39e6ae",
        "pages": "printed 183 (PDF 15), Definition 6.1 and Example 6.2",
        "role": "AP simplicial split filler; explicitly not an A.18 PB3 correction",
    },
    {
        "url": "https://arxiv.org/pdf/0909.4639",
        "sha256": "eb02498dbbbe8ba3f1bce7682cbc6cca19fcb483882bec21d0617cb86d6a17c1",
        "pages": "PDF 1-2, Theorem 1 and Corollaries 1-2",
        "role": "closedness and openness of power verbal subgroups in finitely generated profinite groups",
    },
)

E3 = ((1, 2), (2, 3), (1, 3))
E4 = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))
E5 = (
    (1, 2), (1, 3), (1, 4), (1, 5), (2, 3),
    (2, 4), (2, 5), (3, 4), (3, 5), (4, 5),
)

MISSING_TYPED_INPUTS = (
    "concrete_matched_PB3_PB4_PB5_q_level_manifest_with_finite_tables",
    "six_descended_PB4_to_PB5_cofaces_at_that_same_q_level",
    "actual_elementary_F3_chief_basis_and_base_group_action",
    "typed_PB5_section_base_words_and_prefix_conjugation_matrices",
    "six_pentagon_and_three_bifunctoriality_square_Fox_syzygy_cells",
    "actual_F3_admissible_correction_subspace_after_all_side_gates",
    "authenticated_coset_S3_action_on_the_same_complex_with_equivariance",
    "actual_obstruction_beta_and_comparison_to_the_T29_relative_sign_quotient",
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def canonical_bytes(obj: Any) -> bytes:
    return json.dumps(
        obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def mat_identity(n: int) -> list[list[int]]:
    return [[int(i == j) for j in range(n)] for i in range(n)]


def matmul(a: Sequence[Sequence[int]], b: Sequence[Sequence[int]]) -> list[list[int]]:
    require(not a or len(a[0]) == len(b), "matrix multiplication shape")
    cols = len(b[0]) if b else 0
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(cols)]
        for i in range(len(a))
    ]


def transpose(a: Sequence[Sequence[int]]) -> list[list[int]]:
    return [list(row) for row in zip(*a)] if a else []


def apply_row_swap(a: list[list[int]], i: int, j: int) -> None:
    a[i], a[j] = a[j], a[i]


def apply_col_swap(a: list[list[int]], i: int, j: int) -> None:
    for row in a:
        row[i], row[j] = row[j], row[i]


def apply_row_add(a: list[list[int]], target: int, source: int, multiple: int) -> None:
    a[target] = [x + multiple * y for x, y in zip(a[target], a[source])]


def apply_col_add(a: list[list[int]], target: int, source: int, multiple: int) -> None:
    for row in a:
        row[target] += multiple * row[source]


def apply_row_scale(a: list[list[int]], row: int, scale: int) -> None:
    require(scale in (-1, 1), "only unimodular row scaling is allowed")
    a[row] = [scale * x for x in a[row]]


def unit_smith_certificate(matrix: Sequence[Sequence[int]]) -> dict[str, Any]:
    """Diagonalize a unit-pivot matrix using explicit unimodular operations."""
    work = [list(row) for row in matrix]
    rows = len(work)
    cols = len(work[0]) if rows else 0
    left = mat_identity(rows)
    right = mat_identity(cols)
    operations: list[dict[str, Any]] = []
    pivot = 0
    while pivot < rows and pivot < cols:
        found = None
        for i in range(pivot, rows):
            for j in range(pivot, cols):
                if abs(work[i][j]) == 1:
                    found = (i, j)
                    break
            if found is not None:
                break
        if found is None:
            require(
                all(work[i][j] == 0 for i in range(pivot, rows) for j in range(pivot, cols)),
                "non-unit Smith pivot encountered",
            )
            break
        i, j = found
        if i != pivot:
            apply_row_swap(work, i, pivot)
            apply_row_swap(left, i, pivot)
            operations.append({"kind": "row_swap", "i": i, "j": pivot})
        if j != pivot:
            apply_col_swap(work, j, pivot)
            apply_col_swap(right, j, pivot)
            operations.append({"kind": "col_swap", "i": j, "j": pivot})
        if work[pivot][pivot] == -1:
            apply_row_scale(work, pivot, -1)
            apply_row_scale(left, pivot, -1)
            operations.append({"kind": "row_scale", "row": pivot, "scale": -1})
        require(work[pivot][pivot] == 1, "pivot normalization")
        for i2 in range(rows):
            if i2 != pivot and work[i2][pivot]:
                multiple = -work[i2][pivot]
                apply_row_add(work, i2, pivot, multiple)
                apply_row_add(left, i2, pivot, multiple)
                operations.append(
                    {"kind": "row_add", "target": i2, "source": pivot, "multiple": multiple}
                )
        for j2 in range(cols):
            if j2 != pivot and work[pivot][j2]:
                multiple = -work[pivot][j2]
                apply_col_add(work, j2, pivot, multiple)
                apply_col_add(right, j2, pivot, multiple)
                operations.append(
                    {"kind": "col_add", "target": j2, "source": pivot, "multiple": multiple}
                )
        pivot += 1
    require(matmul(matmul(left, matrix), right) == work, "Smith operation replay")
    rank = sum(1 for i in range(min(rows, cols)) if work[i][i] == 1)
    expected = [[int(i == j and i < rank) for j in range(cols)] for i in range(rows)]
    require(work == expected, "unit Smith diagonal")
    return {
        "rank": rank,
        "reduced": work,
        "left_unimodular": left,
        "right_unimodular": right,
        "operations": operations,
        "unimodular_by_elementary_operations": True,
    }


def rref_mod(rows: Sequence[Sequence[int]], p: int) -> tuple[list[list[int]], list[int]]:
    a = [[x % p for x in row] for row in rows]
    if not a:
        return [], []
    pivot_cols: list[int] = []
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c] % p), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][c], -1, p)
        a[r] = [(inv * x) % p for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c] % p:
                m = a[i][c] % p
                a[i] = [(x - m * y) % p for x, y in zip(a[i], a[r])]
        pivot_cols.append(c)
        r += 1
        if r == len(a):
            break
    return a, pivot_cols


def nullspace_mod(matrix: Sequence[Sequence[int]], p: int) -> list[list[int]]:
    rref, pivots = rref_mod(matrix, p)
    cols = len(matrix[0]) if matrix else 0
    free = [j for j in range(cols) if j not in pivots]
    out: list[list[int]] = []
    for f in free:
        v = [0] * cols
        v[f] = 1
        for row, pc in enumerate(pivots):
            v[pc] = (-rref[row][f]) % p
        out.append(v)
    return out


def canonical_span(vectors: Sequence[Sequence[int]], p: int) -> list[list[int]]:
    if not vectors:
        return []
    reduced, _ = rref_mod(vectors, p)
    return [row for row in reduced if any(x % p for x in row)]


def edge_label(edge: tuple[int, int]) -> str:
    return f"e{edge[0]}{edge[1]}"


def duplicate_edge(edge: tuple[int, int], strand: int) -> dict[tuple[int, int], int]:
    i, j = edge

    def images(v: int) -> tuple[int, ...]:
        if v < strand:
            return (v,)
        if v == strand:
            return (strand, strand + 1)
        return (v + 1,)

    out: dict[tuple[int, int], int] = {}
    for a in images(i):
        for b in images(j):
            e = (min(a, b), max(a, b))
            require(e[0] != e[1], "edge collapsed under duplication")
            out[e] = out.get(e, 0) + 1
    return out


def coface_on_edge(r: int, slot: int, edge: tuple[int, int]) -> dict[tuple[int, int], int]:
    require(0 <= slot <= r + 1, "coface slot")
    if slot == 0:
        return {(edge[0] + 1, edge[1] + 1): 1}
    if slot == r + 1:
        return {edge: 1}
    return duplicate_edge(edge, slot)


def alternating_coface_matrix(
    r: int,
    domain_basis: Sequence[tuple[int, int]],
    codomain_basis: Sequence[tuple[int, int]],
) -> tuple[list[list[int]], list[dict[str, Any]]]:
    row_of = {edge: i for i, edge in enumerate(codomain_basis)}
    matrix = [[0 for _ in domain_basis] for _ in codomain_basis]
    maps: list[dict[str, Any]] = []
    for slot in range(r + 2):
        sign = 1 if slot % 2 == 0 else -1
        columns: list[dict[str, int]] = []
        for j, edge in enumerate(domain_basis):
            image = coface_on_edge(r, slot, edge)
            columns.append({edge_label(k): v for k, v in sorted(image.items())})
            for target, coeff in image.items():
                require(target in row_of, "coface target basis")
                matrix[row_of[target]][j] += sign * coeff
        kind = "left_endpoint" if slot == 0 else (
            "right_endpoint" if slot == r + 1 else f"duplicate_strand_{slot}"
        )
        maps.append({"slot": slot, "sign": sign, "kind": kind, "columns": columns})
    return matrix, maps


Tree = int | tuple["Tree", "Tree"]


def binary_trees(leaves: tuple[int, ...]) -> list[Tree]:
    if len(leaves) == 1:
        return [leaves[0]]
    out: list[Tree] = []
    for cut in range(1, len(leaves)):
        for left in binary_trees(leaves[:cut]):
            for right in binary_trees(leaves[cut:]):
                out.append((left, right))
    return out


def tree_word(tree: Tree) -> str:
    if isinstance(tree, int):
        return str(tree)
    return f"({tree_word(tree[0])}{tree_word(tree[1])})"


def tree_leaves(tree: Tree) -> tuple[int, ...]:
    if isinstance(tree, int):
        return (tree,)
    return tree_leaves(tree[0]) + tree_leaves(tree[1])


def tree_diagonals(tree: Tree, root: bool = True) -> set[tuple[int, int]]:
    if isinstance(tree, int):
        return set()
    leaves = tree_leaves(tree)
    out = tree_diagonals(tree[0], False) | tree_diagonals(tree[1], False)
    if not root:
        out.add((min(leaves) - 1, max(leaves)))
    return out


def rotations(tree: Tree) -> set[Tree]:
    if isinstance(tree, int):
        return set()
    left, right = tree
    out: set[Tree] = set()
    if isinstance(left, tuple):
        a, b = left
        out.add((a, (b, right)))
    if isinstance(right, tuple):
        b, c = right
        out.add(((left, b), c))
    for changed in rotations(left):
        out.add((changed, right))
    for changed in rotations(right):
        out.add((left, changed))
    return out


def face_cycle(vertices: Sequence[int], edges: set[tuple[int, int]]) -> list[int]:
    allowed = set(vertices)
    adjacency = {
        v: sorted(w for w in allowed if (min(v, w), max(v, w)) in edges and w != v)
        for v in vertices
    }
    require(all(len(adjacency[v]) == 2 for v in vertices), "facet is not a cycle")
    start = min(vertices)

    def walk(first: int) -> list[int]:
        path = [start, first]
        while len(path) < len(vertices):
            previous, current = path[-2], path[-1]
            nxt = next(v for v in adjacency[current] if v != previous)
            require(nxt not in path or (len(path) == len(vertices) and nxt == start), "cycle repeat")
            path.append(nxt)
        require(start in adjacency[path[-1]], "cycle does not close")
        return path

    two = [walk(first) for first in adjacency[start]]
    return min(two)


def boundary_sign(cycle: Sequence[int], edge: tuple[int, int]) -> int:
    for i, a in enumerate(cycle):
        b = cycle[(i + 1) % len(cycle)]
        if {a, b} == set(edge):
            return 1 if (a, b) == edge else -1
    return 0


def associahedron_receipt() -> dict[str, Any]:
    trees = sorted(binary_trees((1, 2, 3, 4, 5)), key=tree_word)
    require(len(trees) == 14 and len({tree_word(t) for t in trees}) == 14, "Catalan C4")
    index = {tree_word(t): i for i, t in enumerate(trees)}
    edges: set[tuple[int, int]] = set()
    for i, tree in enumerate(trees):
        for other in rotations(tree):
            j = index[tree_word(other)]
            if i != j:
                edges.add((min(i, j), max(i, j)))
    require(len(edges) == 21, "associahedron edge count")
    diagonal_sets = [tree_diagonals(tree) for tree in trees]
    require(all(len(ds) == 3 for ds in diagonal_sets), "triangulation diagonal count")
    diagonals = sorted(set().union(*diagonal_sets))
    require(len(diagonals) == 9, "hexagon diagonal count")
    faces: list[dict[str, Any]] = []
    for diagonal in diagonals:
        vertices = [i for i, ds in enumerate(diagonal_sets) if diagonal in ds]
        cycle = face_cycle(vertices, edges)
        kind = "square" if len(vertices) == 4 else "pentagon" if len(vertices) == 5 else "invalid"
        require(kind != "invalid", "facet cardinality")
        faces.append(
            {
                "diagonal": list(diagonal),
                "polygon_split": [diagonal[1] - diagonal[0] + 1, 7 - (diagonal[1] - diagonal[0])],
                "kind": kind,
                "vertices": vertices,
                "canonical_cycle": cycle,
            }
        )
    require(sum(f["kind"] == "pentagon" for f in faces) == 6, "six pentagons")
    require(sum(f["kind"] == "square" for f in faces) == 3, "three squares")

    edge_faces: dict[tuple[int, int], list[tuple[int, int]]] = {e: [] for e in edges}
    for fi, face in enumerate(faces):
        for edge in edges:
            sign = boundary_sign(face["canonical_cycle"], edge)
            if sign:
                edge_faces[edge].append((fi, sign))
    require(all(len(rows) == 2 for rows in edge_faces.values()), "two facets per edge")
    orientation: dict[int, int] = {0: 1}
    queue = [0]
    while queue:
        fi = queue.pop(0)
        for entries in edge_faces.values():
            if entries[0][0] == fi:
                (_, sf), (gj, sg) = entries
            elif entries[1][0] == fi:
                (_, sf), (gj, sg) = entries[1], entries[0]
            else:
                continue
            wanted = -orientation[fi] * sf * sg
            if gj in orientation:
                require(orientation[gj] == wanted, "facet orientation consistency")
            else:
                orientation[gj] = wanted
                queue.append(gj)
    require(len(orientation) == 9, "oriented dual graph connected")
    total_boundary = {edge: 0 for edge in edges}
    for fi, face in enumerate(faces):
        cycle = face["canonical_cycle"]
        if orientation[fi] == -1:
            cycle = [cycle[0]] + list(reversed(cycle[1:]))
        face["orientation_multiplier"] = orientation[fi]
        face["oriented_cycle"] = cycle
        vertex_boundary = [0] * len(trees)
        for edge in edges:
            sign = boundary_sign(cycle, edge)
            if sign:
                total_boundary[edge] += sign
                vertex_boundary[edge[0]] -= sign
                vertex_boundary[edge[1]] += sign
        require(not any(vertex_boundary), "cellular d1*d2 cancellation")
        face["boundary_of_boundary_zero"] = True
    require(not any(total_boundary.values()), "oriented boundary of K5 cancels")
    return {
        "model": "binary parenthesizations of five inputs / triangulations of a hexagon",
        "vertices": [
            {
                "index": i,
                "parenthesization": tree_word(tree),
                "diagonals": [list(x) for x in sorted(diagonal_sets[i])],
            }
            for i, tree in enumerate(trees)
        ],
        "rotation_edges": [list(edge) for edge in sorted(edges)],
        "vertex_count": 14,
        "edge_count": 21,
        "faces": faces,
        "face_counts": {"pentagon": 6, "square": 3},
        "every_edge_in_two_faces": True,
        "each_face_boundary_of_boundary_zero": True,
        "oriented_three_cell_boundary_cancels": True,
        "three_square_cells_are_explicit": True,
    }


def vector_name(vector: Sequence[int], basis: Sequence[tuple[int, int]]) -> str:
    terms = []
    for coeff, edge in zip(vector, basis):
        if coeff:
            terms.append(f"{coeff:+d}{edge_label(edge)}")
    return "0" if not terms else "".join(terms).lstrip("+")


def build_phase_a() -> dict[str, Any]:
    d3, maps3 = alternating_coface_matrix(3, E3, E4)
    d4, maps4 = alternating_coface_matrix(4, E4, E5)
    smith3 = unit_smith_certificate(d3)
    smith4 = unit_smith_certificate(d4)
    require(smith3["rank"] == smith4["rank"] == 3, "universal ranks")
    require(matmul(d4, d3) == [[0] * len(E3) for _ in E5], "D4*D3")

    image_basis: list[list[int]] = []
    preimages: list[list[int]] = []
    for col in transpose(d3):
        sign = next((x for x in col if x), 0)
        require(abs(sign) == 1 and sum(x != 0 for x in col) == 1, "D3 primitive column")
        image_basis.append([sign * x for x in col])
        pre = [0] * len(E3)
        pre[len(preimages)] = sign
        preimages.append(pre)
    paired = sorted(zip(image_basis, preimages), key=lambda row: row[0].index(1))
    image_basis = [row[0] for row in paired]
    preimages = [row[1] for row in paired]

    rank4 = smith4["rank"]
    right4 = smith4["right_unimodular"]
    kernel_basis = [[right4[i][j] for i in range(len(E4))] for j in range(rank4, len(E4))]
    kernel_basis = sorted(kernel_basis, key=lambda v: next(i for i, x in enumerate(v) if x))
    require(kernel_basis == image_basis, "integral kernel equals image")
    require(
        all(matmul(d4, [[x] for x in v]) == [[0] for _ in E5] for v in kernel_basis),
        "kernel replay",
    )
    require(
        all(
            matmul(d3, [[x] for x in p]) == [[x] for x in v]
            for p, v in zip(preimages, kernel_basis)
        ),
        "preimage replay",
    )

    kernel3 = nullspace_mod(d4, 3)
    image3 = transpose(d3)
    require(canonical_span(kernel3, 3) == canonical_span(image3, 3), "F3 exactness")
    require(len(canonical_span(image3, 3)) == 3, "F3 rank")
    expected_preimage_formula = {
        "input_basis": [edge_label(E4[i]) for i in (0, 2, 5)],
        "output_basis": [edge_label(e) for e in E3],
        "matrix_columns": preimages,
        "formula": "a*e12+b*e14+c*e34 -> a*e12-b*e13+c*e23",
    }
    require(
        [vector_name(row, E3) for row in preimages] == ["1e12", "-1e13", "1e23"],
        "explicit correction formula",
    )
    return {
        "token": PHASE_A_TOKEN,
        "coface_construction": "endpoint insertion plus strand duplication; no copied matrix literal",
        "bases": {
            "H1_PB3": [edge_label(e) for e in E3],
            "H1_PB4": [edge_label(e) for e in E4],
            "H1_PB5": [edge_label(e) for e in E5],
        },
        "PB3_to_PB4_cofaces": maps3,
        "PB4_to_PB5_cofaces": maps4,
        "D3": d3,
        "D4": d4,
        "D3_column_images": [vector_name(col, E4) for col in transpose(d3)],
        "D4_column_images": [vector_name(col, E5) for col in transpose(d4)],
        "D4_D3_zero": True,
        "integer_certificate": {
            "D3_unit_smith": smith3,
            "D4_unit_smith": smith4,
            "image_D3_basis": image_basis,
            "kernel_D4_basis": kernel_basis,
            "split_exact": True,
            "preimage": expected_preimage_formula,
        },
        "F3_certificate": {
            "prime": 3,
            "rank_D3": len(canonical_span(image3, 3)),
            "rank_D4": len(rref_mod(d4, 3)[1]),
            "image_D3_rref": canonical_span(image3, 3),
            "kernel_D4_rref": canonical_span(kernel3, 3),
            "split_exact": True,
            "preimage_matrix_columns_mod3": [[x % 3 for x in row] for row in preimages],
        },
        "associahedron_K5": associahedron_receipt(),
    }


def resolve_path(path_text: str) -> Path:
    path = Path(path_text)
    return path if path.is_absolute() else ROOT / path


def text_evidence(path_text: str, markers: Sequence[str]) -> dict[str, Any]:
    path = resolve_path(path_text)
    require(path.is_file(), f"missing evidence file: {path_text}")
    text = path.read_text(encoding="utf-8")
    found = []
    lines = text.splitlines()
    for marker in markers:
        matches = [i + 1 for i, line in enumerate(lines) if marker in line]
        require(matches, f"missing marker {marker!r} in {path_text}")
        found.append({"marker": marker, "first_line": matches[0], "occurrences": len(matches)})
    return {"path": path_text.replace("\\", "/"), "sha256": sha256(path), "markers": found}


def json_evidence(path_text: str, expected_schema: str, fields: Sequence[str]) -> dict[str, Any]:
    path = resolve_path(path_text)
    require(path.is_file(), f"missing JSON evidence: {path_text}")
    obj = json.loads(path.read_text(encoding="utf-8"))
    require(obj.get("schema") == expected_schema, f"schema drift: {path_text}")
    values: dict[str, Any] = {}
    for dotted in fields:
        value: Any = obj
        for key in dotted.split("."):
            require(isinstance(value, dict) and key in value, f"missing field {dotted}: {path_text}")
            value = value[key]
        values[dotted] = value
    return {"path": path_text.replace("\\", "/"), "sha256": sha256(path), "fields": values}


def evidence_inventory() -> dict[str, Any]:
    files = {
        "T29_T30": text_evidence(
            "docs/対話帳.md",
            ("## T-29(", "## T-30(", "actual twisted 3-primary sign exactness: FINITE TYPED TEST NOT YET RUN"),
        ),
        "power_tower_audit": text_evidence(
            "sol/luna_reply_157i_power_tower_audit.md",
            ("Nikolov--Segal", "(P_4(q))_PB3 = P_3(q)", "overline(M) intersection P_3(q)"),
        ),
        "chief_contract": text_evidence(
            "sol/luna_reply_157cp_c5_surgery_torsor_chief.md",
            ("D_A18 : C -> Q_A18", "beta(q) in Q_A18", "schema d972-b4-c5-chief/v1"),
        ),
        "B5_audit": text_evidence(
            "sol/luna_reply_157cr_b5_kernel_surgery.md",
            ("E3,E4,E5", "Typed B5 horn-surgery lemma", "D_K5 = 0"),
        ),
        "axis_selector": text_evidence(
            "sol/luna_reply_157co_axis_chief_selector.md",
            ("A concrete abstract countermodel is the sign module", "There is no frozen production receipt", "complete literal A.18 obstruction/correction complex"),
        ),
        "index3_transfer": text_evidence(
            "sol/luna_reply_157z_index3_transfer.md",
            ("C^3_{\\rm syzygy}", "p=3", "typed comparison"),
        ),
        "fixed_class": text_evidence(
            "sol/luna_reply_157w_fixed_obstruction_class.md",
            ("Fox/Jacobian d1", "a genuine d2", "fixed obstruction class for the current D972 shadows: UNKNOWN"),
        ),
        "literal_producer": text_evidence(
            "search/d972_b4_literal_row18_stage_v2.g",
            ("schema:=\"d972-b4-literal-row18-stage/v1\"", "coface_count:=5", "chief_dimensions:=[24]", "correction_count:=64"),
        ),
        "literal_checker": text_evidence(
            "search/check_d972_b4_literal_row18_stage_v2.py",
            ("literal 18+5*28 A.18 transport", "chief_dimensions", "power_inputs=((1,root"),
        ),
        "phase2b_finite_group": json_evidence(
            "search/certs/d972_phase2b_nonsplit_v1_20260813.json",
            "d972_phase2b_nonsplit/v1",
            (
                "G3_receipt.source_pure_quotient",
                "G3_receipt.source_pure_quotient_order",
                "G3_receipt.E_perfect",
                "G3_receipt.G9_solvable",
            ),
        ),
        "roof_universe": json_evidence(
            "search/certs/d972_b4_word_key_artifact_v1_20260816.json",
            "d972-b4-word-key-artifact/v1",
            ("count", "source_target_key_digest", "frozen_tuple_sha256"),
        ),
        "packageGT_formulas": text_evidence(
            "thirdparty/packageGT/extracted/PackageGT/PaB.py",
            ("def fi1_23_4", "def fi123", "def fi234", "def penta", "def conjBySig1"),
        ),
        "auxiliary_Burau": text_evidence(
            "sol/luna_reply_153_b5_burau_fiber.md",
            ("supports `q=3` and `q=4`", "the five literal A.18 pairs", "all-pass remains `UNKNOWN`"),
        ),
    }
    table = [
        {
            "id": "B1_matched_q_level_groups",
            "status": "PARTIAL_NOT_TYPED",
            "evidence": ["power_tower_audit", "phase2b_finite_group", "literal_producer"],
            "derivation": "The abstract pure profinite power tower is sound and one PB3/PB4 finite replay exists, but the replay is not a concrete common Pi_r[q] manifest and has no PB5 table.",
            "missing": [MISSING_TYPED_INPUTS[0]],
        },
        {
            "id": "B2_descended_cofaces",
            "status": "PARTIAL_FIVE_ONLY",
            "evidence": ["literal_producer", "literal_checker", "packageGT_formulas"],
            "derivation": "Five literal PB3-to-PB4 A.18 maps are reconstructed and replayed; no six PB4-to-PB5 maps on the same finite quotient are present.",
            "missing": [MISSING_TYPED_INPUTS[1]],
        },
        {
            "id": "B3_actual_F3_chief_module",
            "status": "MISSING",
            "evidence": ["literal_producer", "axis_selector"],
            "derivation": "The current authenticated chief is C2^24. The F3 sign object in 157co is an abstract countermodel, not an actual row18 chief basis/action.",
            "missing": [MISSING_TYPED_INPUTS[2]],
        },
        {
            "id": "B4_Fox_basepoint_transport",
            "status": "PARTIAL_PB4_ONLY",
            "evidence": ["literal_producer", "literal_checker", "fixed_class"],
            "derivation": "The row18 word and direct PB4 finite evaluations exist, but the PB5 section and all prefix-conjugation matrices for a typed Fox derivative do not.",
            "missing": [MISSING_TYPED_INPUTS[3]],
        },
        {
            "id": "B5_relation_and_syzygy_cells",
            "status": "PARTIAL_RELATIONS_NO_ARITY5_SYZYGY",
            "evidence": ["chief_contract", "literal_producer", "B5_audit", "fixed_class"],
            "derivation": "Two hexagons and the literal PB4 pentagon are evaluated, while the six transported arity-five pentagons and three square cells are absent.",
            "missing": [MISSING_TYPED_INPUTS[4]],
        },
        {
            "id": "B6_admissible_correction_space",
            "status": "PARTIAL_WRONG_CHARACTERISTIC_AND_COMPLEX",
            "evidence": ["literal_producer", "literal_checker", "chief_contract"],
            "derivation": "A 64-element C2 correction slice with side gates is exact for powers a=1,2, but it is not the F3 C_adm for a PB3/PB4/PB5 chief complex.",
            "missing": [MISSING_TYPED_INPUTS[5]],
        },
        {
            "id": "B7_coset_action_on_same_complex",
            "status": "MISSING_TYPED_COMPARISON",
            "evidence": ["T29_T30", "axis_selector", "index3_transfer", "fixed_class"],
            "derivation": "The roof coset S3 action is derived abstractly, but no matrices act on the same PB3/PB4/PB5 cells and no equivariance certificate exists; strand S3 is not substituted.",
            "missing": [MISSING_TYPED_INPUTS[6]],
        },
        {
            "id": "B8_beta_and_relative_sign_comparison",
            "status": "MISSING",
            "evidence": ["T29_T30", "chief_contract", "axis_selector"],
            "derivation": "Base residual masks and an abstract sign countermodel exist, but no actual F3 beta or map to typed ker(d2)/im(d1) is authenticated.",
            "missing": [MISSING_TYPED_INPUTS[7]],
        },
    ]
    require(all(not row.get("sufficient", False) for row in table), "inventory cannot silently pass")
    return {"files": files, "availability_table": table, "all_required_inputs_present": False}


def source_receipt() -> dict[str, Any]:
    local = []
    for row in PRIMARY_LOCAL:
        path = resolve_path(row["path"])
        require(path.is_file(), f"missing primary PDF: {row['path']}")
        actual = sha256(path)
        require(actual == row["sha256"], f"primary PDF hash drift: {row['path']}")
        local.append({**row, "actual_sha256": actual, "image_checked": True})
    source_files = {}
    for path_text in (
        "search/d972_b345_power_syzygy_v1.py",
        "search/check_d972_b345_power_syzygy_v1.py",
    ):
        path = resolve_path(path_text)
        require(path.is_file(), f"missing source file: {path_text}")
        source_files[path_text] = sha256(path)
    return {
        "primary_local": local,
        "primary_remote_audited": [{**row, "image_checked": True} for row in PRIMARY_REMOTE],
        "source_files": source_files,
    }


def power_tower_receipt() -> dict[str, Any]:
    return {
        "definitions": {
            "Pi_r": "profinite completion of PB_r",
            "N_r_q": "closed subgroup generated by all qth powers in Pi_r",
            "Pi_r_q": "Pi_r / N_r(q)",
            "r_values": [3, 4, 5],
        },
        "openness": {
            "proved": True,
            "source": "Nikolov-Segal, Powers in finite groups, Theorem 1 and Corollaries 1-2; positive RBP enters Corollary 2",
            "reason": "Pi_r is topologically finitely generated; the algebraic q-power verbal subgroup has finite width, is closed, and is open",
        },
        "characteristic": {
            "proved": True,
            "reason": "automorphisms preserve qth powers and hence their closed generated subgroup",
        },
        "map_compatibility": {
            "proved": True,
            "maps": ["cofaces", "strand deletions", "strand doublings", "endpoint insertions"],
            "reason": "continuous homomorphisms send g^q to phi(g)^q and hence N_r(q) into N_s(q)",
        },
        "endpoint_preimage_equality": {
            "proved": True,
            "identity": "insertion^{-1}(N_{r+1}(q)) = N_r(q)",
            "proof": "forward inclusion uses insertion(N_r)<=N_{r+1}; reverse inclusion applies the deletion retraction p with p*insertion=id and p(N_{r+1})<=N_r",
        },
        "fixed_roof_typing": "use profinite closure(M_r) intersect N_r(q), with the five-coface inverse-image equality of 157i; never a discrete raw verbal subgroup",
        "forbidden_substitutions": [
            "set of qth powers",
            "unclosed discrete verbal subgroup",
            "full-braid power subgroup",
        ],
    }


def build_receipt() -> dict[str, Any]:
    phase_a = build_phase_a()
    inventory = evidence_inventory()
    require(not inventory["all_required_inputs_present"], "Phase C unexpectedly enabled")
    return {
        "schema": SCHEMA,
        "generated_by": "search/d972_b345_power_syzygy_v1.py",
        "sources": source_receipt(),
        "fixed_checkpoints": {
            "T29_T30_fixed": True,
            "full_non_gentle_B4_target": True,
            "strict_PB5_deletion_kernel_not_an_allowed_PB3_correction": True,
            "coset_S3_not_identified_with_strand_relabelling_S3": True,
        },
        "power_tower": power_tower_receipt(),
        "power_axes": {
            "q": {
                "meaning": "matched pure profinite subgroup-filtration exponent",
                "not_roof_power": True,
            },
            "a_mod_9": {
                "meaning": "row18 roof-power residue",
                "arithmetic_outside_residues": [1, 2, 4, 5, 7, 8],
                "existing_exact_slice": [1, 2],
                "not_yet_scanned": [4, 5, 7, 8],
            },
            "powered_basepoint_hook": {
                "required_fields": [
                    "q",
                    "a_mod_9",
                    "canonical_short_roof_representative",
                    "fine_fibre_size_64",
                    "fine_fibre_equality_certificate_sha256",
                ],
                "raw_GT_compose_word_forbidden": True,
            },
        },
        "phase_a": phase_a,
        "phase_b": inventory,
        "phase_c": {
            "executed": False,
            "reason": MISSING_TOKEN,
            "missing_typed_inputs": list(MISSING_TYPED_INPUTS),
            "universal_H1_tensor_substitution_used": False,
            "sign_class_decided": False,
        },
        "constructive_next_step": {
            "schema_needed": "d972-b345-q-chief/v1",
            "scope": "one actual first-bad elementary F3 chief step",
            "minimal_q_candidate": 3,
            "q_reason": "3 is the smallest matched pure-power exponent capable of exposing the surviving characteristic-three layer; if the row18 marked basepoint loses a required side gate, increase q in a divisibility chain and record the first passing q rather than changing the meaning of q",
            "auto_generable_from_existing_row18": [
                "PB3/PB4 marked generator images in E, P, and G9",
                "the five literal A.18 PB3-to-PB4 word maps",
                "row18 base word, its a=1,2 canonical representatives, and the exact 64-word correction enumeration",
                "the existing B4 Artin action and current marking/charming/onto/settlement replay fields",
                "the universal six PB4-to-PB5 word substitutions and the oriented 6-pentagon/3-square combinatorial skeleton from Phase A",
            ],
            "new_construction_required": [
                "construct the finite maximal exponent-q quotients Pi_r[q] for r=3,4,5 from standard PB_r presentations; for q=3 use the terminal exponent-three p-quotient and certify completeness, not a truncated nilpotent quotient",
                "combine the q-power quotients with the fixed roof kernels by the diagonal-image/fibre-product construction Pi_r/(closure(M_r) intersect N_r(q))",
                "construct the compatible PB5 roof/kernel closure and prove all six cofaces plus required deletions descend with endpoint retractions",
                "extract one actual elementary F3 chief factor, its action, sections, and basepoint prefix-conjugation matrices",
                "Fox-linearize the two hexagons, literal pentagon, six transported pentagons, and three squares; derive C_adm, beta, and the coset-action comparison on that same complex",
            ],
            "required_payload": list(MISSING_TYPED_INPUTS),
            "then": "derive d1/d2 by Fox transport, compute typed H=ker(d2)/im(d1|C_adm), compare the T29 relative sign quotient, and replay an actual correction or dual obstruction",
        },
        "phase_a_token": PHASE_A_TOKEN,
        "terminal": MISSING_TOKEN,
        "B4_AB_impact": "no A/B decision; only the universal untwisted complex is split exact and the exact missing typed finite input is isolated",
    }


def self_test(receipt: dict[str, Any]) -> None:
    require(receipt["phase_a"]["D4_D3_zero"], "selftest D4D3")
    require(receipt["phase_a"]["integer_certificate"]["split_exact"], "selftest Z exactness")
    require(receipt["phase_a"]["F3_certificate"]["split_exact"], "selftest F3 exactness")
    k5 = receipt["phase_a"]["associahedron_K5"]
    require(k5["face_counts"] == {"pentagon": 6, "square": 3}, "selftest K5 faces")
    require(k5["oriented_three_cell_boundary_cancels"], "selftest K5 boundary")
    mutated = [row[:] for row in receipt["phase_a"]["D3"]]
    mutated[1][0] += 1
    require(matmul(receipt["phase_a"]["D4"], mutated) != [[0] * 3 for _ in E5], "negative matrix mutation")
    require(receipt["terminal"] == MISSING_TOKEN and receipt["phase_c"]["missing_typed_inputs"], "fail-closed terminal")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    receipt = build_receipt()
    if args.self_test:
        self_test(receipt)
    payload = canonical_bytes(receipt) + b"\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(payload)
    print(PHASE_A_TOKEN)
    print(MISSING_TOKEN)
    print("receipt_sha256=" + hashlib.sha256(payload).hexdigest())
    print("output=" + str(args.output))


if __name__ == "__main__":
    main()
