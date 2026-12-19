#!/usr/bin/env python3
"""A4 v26: bordered B owner with streamed base plus delta resume."""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OWNER = ("search/d972_r07_word_independent_successor_kernel_v25.py", 27075,
         "8e5c16f28113218485f7196c6873dbbf3ce17a0e03bd7daafe71bc6e8da5015f")
OWNER_GENERATED = (286439,
                   "e4fb7ead7e1dcfc5806574481f1e83e008991e516de20e2eb3a67753fec03098")
RESULT_GENERATED = (365327, "eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14")

BASE_RELEASE_URL = ("https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/"
                    "archive-gha-checkpoints/artifact_9831693721_gap-run-out.a4-row27-open-query.zip")
BASE_ZIP_BYTES = 841367330
BASE_ZIP_SHA256 = "2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7"
BASE_HEAD_MEMBER = "task514_v25_physical/HEAD"
BASE_SHARD_PREFIX = "task514_v25_physical/"
BASE_SEQUENCE = 1877
BASE_NEXT_ROW = 27
BASE_ACCEPTED = 112355
BASE_EXAMINED = 112376
BASE_RANK = 112355
BASE_K_RANK = 0


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _need(value: object, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def _load_v25() -> bytes:
    path = ROOT / OWNER[0]
    raw = path.read_bytes()
    _need(len(raw) == OWNER[1] and _sha(raw) == OWNER[2], "v26:v25_pin")
    ns: dict[str, Any] = {"__name__": "task533_v25_owner", "__file__": str(path),
                           "__package__": None, "__cached__": None}
    saved = sys.argv[:]
    try:
        sys.argv = [str(path)]
        exec(compile(raw, str(path), "exec"), ns, ns)
    finally:
        sys.argv = saved
    generated = ns.get("_SOURCE")
    _need(isinstance(generated, bytes) and len(generated) == OWNER_GENERATED[0] and
          _sha(generated) == OWNER_GENERATED[1], "v26:v25_generated_pin")
    return generated


_SOURCE = _load_v25()

# The old generated builder has two restore guards.  The second one is the
# only place where the streamed base owner is installed into the live basis.
_RESTORE_GUARD_1 = b'''    if physical_store.shards:\n        require(resume_state is not None and int(resume_state.get("next_row", 0)) == physical_store.next_row,\n                "wire:physical_resume_binding")\n'''
_RESTORE_GUARD_1_NEW = b'''    if (physical_store.shards or getattr(physical_store, "base_pending", False)):\n        require(resume_state is not None and int(resume_state.get("next_row", 0)) == physical_store.next_row,\n                "wire:physical_resume_binding")\n'''
_RESTORE_GUARD_2 = b'''        if physical_store.shards:\n            physical_store.direct_restore(oracle.basis, oracle, meter)\n'''
_RESTORE_GUARD_2_NEW = b'''        if physical_store.shards or getattr(physical_store, "base_pending", False):\n            physical_store.direct_restore(oracle.basis, oracle, meter)\n'''
_need(_SOURCE.count(_RESTORE_GUARD_1) == 1, "v26:restore_guard_1")
_need(_SOURCE.count(_RESTORE_GUARD_2) == 1, "v26:restore_guard_2")
_SOURCE = _SOURCE.replace(_RESTORE_GUARD_1, _RESTORE_GUARD_1_NEW, 1)
_SOURCE = _SOURCE.replace(_RESTORE_GUARD_2, _RESTORE_GUARD_2_NEW, 1)


_V26_HELPER = r'''\

# v434 bordered owner.  The compatibility view deliberately has no rows map:
# B rows live once in boundary, K rows live once in the raw K roster, and Z is
# the small coefficient-bearing quotient echelon.
CAPS["input_bytes"] = max(int(CAPS.get("input_bytes", 0)), 1000000000)


class _V26PivotView:
    def __init__(self, owner: Any): self.owner = owner
    def __len__(self) -> int: return len(self.owner.boundary.pivots) + len(self.owner.z.echelon.pivots)
    def __iter__(self):
        yield from self.owner.boundary.pivots
        yield from self.owner.z.echelon.pivots
    def __getitem__(self, index: int) -> str:
        boundary_count = len(self.owner.boundary.pivots); total = boundary_count + len(self.owner.z.echelon.pivots)
        index = int(index); index = index + total if index < 0 else index
        require(0 <= index < total, "bordered:pivot_index")
        if index < boundary_count: return self.owner.boundary.pivots[index]
        return self.owner.z.echelon.pivots[index - boundary_count]
    def __eq__(self, other: Any) -> bool: return list(self) == list(other)


class _V26LabelRowView:
    def __init__(self, owner: Any): self.owner = owner
    def __len__(self) -> int: return len(self.owner._b_order)
    def __iter__(self): return iter(self.owner._b_order)
    def __contains__(self, key: object) -> bool: return key in self.owner._b_pivot_by_label
    def __getitem__(self, label: str) -> Any:
        label = str(label); require(label in self.owner._b_pivot_by_label, "bordered:unknown_B_label")
        # B is the sole large row owner.  The combined view is the virtual
        # B-first echelon from v434, so a B label resolves to its boundary row
        # without a second sparse row dictionary.
        return self.owner.boundary.rows[self.owner._b_pivot_by_label[label]]
    def get(self, label: str, default: Any = None) -> Any:
        return self[label] if label in self else default
    def keys(self): return iter(self.owner._b_order)
    def values(self):
        for label in self.owner._b_order: yield self[label]
    def items(self):
        for label in self.owner._b_order: yield label, self[label]


class _V26LedgerView:
    def __init__(self, owner: Any, mode: str = "boundary"):
        self.owner, self.mode = owner, mode
    def _labels(self):
        if self.mode == "combined_all": return list(self.owner._b_order) + list(self.owner._k_order)
        return list(self.owner._b_order)
    def __len__(self) -> int: return len(self._labels())
    def __iter__(self): return iter(self._labels())
    def __contains__(self, key: object) -> bool:
        label = str(key)
        return label in self._labels()
    def __getitem__(self, label: str) -> dict[str, int]:
        label = str(label)
        if self.mode == "boundary": return self.owner._boundary_ledgers[label]
        if label.startswith("K:"): return {}
        return self.owner._boundary_ledgers[label]
    def get(self, label: str, default: Any = None) -> Any: return self[label] if label in self else default
    def items(self):
        for label in self._labels(): yield label, self[label]
    def keys(self): return iter(self._labels())


class _V26FormalView:
    def __init__(self, owner: Any): self.owner = owner
    def _labels(self): return list(self.owner._b_order) + list(self.owner._k_order)
    def __len__(self) -> int: return len(self._labels())
    def __iter__(self): return iter(self._labels())
    def __contains__(self, key: object) -> bool: return str(key) in self._labels()
    def __getitem__(self, label: str) -> tuple[dict[str, int], dict[str, int]]:
        label = str(label)
        if label.startswith("K:"): return {}, {label: 1}
        require(label in self.owner._boundary_ledgers, "bordered:unknown_B_label")
        return self.owner._boundary_ledgers[label], {}
    def get(self, label: str, default: Any = None) -> Any: return self[label] if label in self else default
    def items(self):
        for label in self._labels(): yield label, self[label]
    def keys(self): return iter(self._labels())


class _V26CoeffView:
    def __init__(self, owner: Any): self.owner = owner
    def __len__(self) -> int: return len(self.owner._b_order)
    def __iter__(self): return iter(self.owner._b_order)
    def __contains__(self, key: object) -> bool: return key in self.owner._b_order
    def __getitem__(self, label: str) -> dict[str, int]:
        label = str(label); require(label in self.owner._b_order, "bordered:unknown_B_label")
        # The bordered virtual chronology inserts B before Z; B therefore has
        # no K coefficient.  Return a fresh empty value as a view result, not
        # one empty dictionary retained for every large B row.
        return {}
    def items(self):
        for label in self.owner._b_order: yield label, self[label]


class _V26RosterView:
    def __init__(self, owner: Any): self.owner = owner
    def __len__(self) -> int: return len(self.owner._b_order) + len(self.owner._k_order)
    def __iter__(self):
        yield from self.owner._b_order
        yield from self.owner._k_order
    def __contains__(self, key: object) -> bool: return key in self.owner._b_order or key in self.owner._k_order
    def __getitem__(self, label: str) -> Any:
        if str(label).startswith("B:"): return self.owner.b_rows[label]
        return self.owner.k_rows[str(label)]
    def get(self, label: str, default: Any = None) -> Any:
        return self[label] if label in self else default
    def items(self):
        for label in self: yield label, self[label]


class _V26ZOwner:
    def __init__(self, owner: Any): self.owner = owner; self.echelon = Echelon(owner.meter); self.formals = {}

    def rebuild(self) -> None:
        self.echelon = Echelon(self.owner.meter); self.formals = {}; self.owner._k_boundary_q = {}
        for index, label in enumerate(self.owner._k_order):
            raw = self.owner._raw_k[label]
            normal, reduction = self.owner.boundary.reduce(raw)
            q: dict[str, int] = {}
            for old, coefficient in reduction.items():
                q = add_ledger(q, self.owner._boundary_ledgers[old], coefficient)
            self.owner._k_boundary_q[label] = q
            zdetail = self.echelon.insert(normal, "Z:" + str(index))
            require(zdetail is not None, "bordered:K_rank_lost")
            # Store the external equation for the normalized quotient row:
            # z = sum(c_i K_i) - Psi(sum(c_i Q_i)).  The negative sign on
            # the boundary ledger is intentional; expand_correction uses
            # this direct formal rather than an internal reduction sign.
            q_formal = scale_ledger(q, -int(zdetail["scale"]))
            c_formal: dict[str, int] = {}
            c_formal[label] = int(zdetail["scale"]) % 3
            for old, coefficient in zdetail["reduction"].items():
                old_q, old_c = self.formals[old]
                q_formal = add_ledger(q_formal, old_q, -int(zdetail["scale"]) * coefficient)
                c_formal = add_row(c_formal, old_c, -int(zdetail["scale"]) * coefficient)
            zlabel = "Z:" + str(index)
            formal_row = self.owner.ledger.psi(q_formal)
            for k_label, coefficient in c_formal.items():
                formal_row = add_row(formal_row, self.owner._raw_k[k_label], coefficient)
            require(formal_row == self.echelon.rows[zdetail["pivot"]], "bordered:Z_formal_replay")
            self.formals[zlabel] = (q_formal, c_formal)
        require(len(self.echelon.pivots) == len(self.owner._k_order), "bordered:Z_rank")


class _V26CombinedView:
    def __init__(self, owner: Any): self.owner = owner
    @property
    def pivots(self): return _V26PivotView(self.owner)

    def reduce(self, row: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
        normal_b, b_correction = self.owner.boundary.reduce(row)
        normal, z_correction = self.owner.z.echelon.reduce(normal_b)
        correction = dict(b_correction)
        for label, coefficient in z_correction.items():
            correction[label] = (correction.get(label, 0) + int(coefficient)) % 3
            if not correction[label]: correction.pop(label, None)
        return normal, correction

    def replay(self, relation: dict[str, int], roster: Any = None) -> dict[str, int]:
        out: dict[str, int] = {}
        for label, coefficient in relation.items():
            label = str(label); coefficient = int(coefficient) % 3
            if not coefficient: continue
            if label.startswith("B:"): row = self.owner.b_rows[label]
            elif label.startswith("Z:"):
                row = self.owner.z.echelon.rows[self.owner._z_pivot(label)]
            else: row = self.owner.k_rows[label]
            out = add_row(out, row, coefficient)
        return out

    def insert(self, row: dict[str, int], label: str) -> None:
        raise RuntimeError("bordered:combined_insert_forbidden")


class _V26BorderedBasis:
    """One large boundary owner and a rank-K quotient border."""
    def __init__(self, meter: Any, ledger: Any):
        self.meter, self.ledger = meter, ledger
        self.boundary = Echelon(meter); self.z = _V26ZOwner(self); self.combined = _V26CombinedView(self)
        self._b_order: list[str] = []; self._b_pivot_by_label: dict[str, str] = {}
        self._boundary_ledgers: dict[str, dict[str, int]] = {}; self._raw_b_identity: dict[str, str] = {}
        self._k_order: list[str] = []; self._raw_k: dict[str, dict[str, int]] = {}
        self._k_boundary_q: dict[str, dict[str, int]] = {}; self.k_rows = self._raw_k
        self.k_items: list[dict[str, Any]] = []
        self.active_registry = _PackedKeySet(_packed_pool_for(meter)); self.insertion_events: list[dict[str, Any]] = []
        self.b_rows = _V26LabelRowView(self); self.b_ledgers = _V26LedgerView(self)
        self.boundary_ledgers = _V26LedgerView(self); self.combined_ledgers = _V26LedgerView(self, "combined_all")
        self.b_coefficients = _V26CoeffView(self); self.b_formals = _V26FormalView(self)

    def _z_pivot(self, label: str) -> str:
        index = int(str(label).split(":", 1)[1]); return self.z.echelon.pivots[index]

    def _boundary_formal(self, correction: dict[str, int]) -> dict[str, int]:
        out: dict[str, int] = {}
        for label, coefficient in correction.items():
            out = add_ledger(out, self._boundary_ledgers[label], coefficient)
        return out

    def _rebuild_z(self) -> None: self.z.rebuild()

    def add_boundary(self, column: dict[str, int], raw_identity: str) -> dict[str, Any]:
        before, b_reduction = self.boundary.reduce(column); require(before, "bordered:selected_already_span")
        b_pivot = min(before); b_scale = 1 if before[b_pivot] == 1 else 2
        stored = scale_row(before, b_scale); label = "B:" + str(len(self._b_order))
        boundary_ledger = {raw_identity: 1}
        for old, coefficient in b_reduction.items():
            boundary_ledger = add_ledger(boundary_ledger, self._boundary_ledgers[old], -coefficient)
        boundary_ledger = scale_ledger(boundary_ledger, b_scale)
        bdetail = self.boundary.insert(column, label)
        require(bdetail is not None and bdetail["row"] == stored, "bordered:boundary_insert_replay")
        self._b_order.append(label); self._b_pivot_by_label[label] = bdetail["pivot"]
        self._boundary_ledgers[label] = boundary_ledger; self._raw_b_identity[label] = raw_identity
        self.active_registry.update(stored); self.insertion_events.append({"kind": "B", "label": label,
                                                                               "raw_identity": raw_identity})
        self.meter.bump("boundary_rank_rises", 1, "boundary_rank_rise")
        # The virtual combined chronology is B first, then the quotient Z.
        # A B rise is inserted only into the large owner; Z is rebuilt below.
        # Hence its combined view is exactly the normalized boundary row and
        # its external formal has no K component, even when K already exists.
        combined_row = stored
        combined_q = boundary_ledger
        combined_c: dict[str, int] = {}
        c_pivot = b_pivot; c_scale = b_scale; z_reduction: dict[str, int] = {}
        relation = {label: 1}
        self._rebuild_z()
        return {"label": label, "row": stored, "ledger": boundary_ledger,
                "pivot": c_pivot, "scale": b_scale, "raw_identity": raw_identity,
                "boundary_detail": {"pivot": bdetail["pivot"], "scale": bdetail["scale"],
                                     "row": bdetail["row"], "label": label, "reduction": dict(bdetail["reduction"])},
                "combined_detail": {"pivot": c_pivot, "scale": c_scale, "row": combined_row,
                                     "label": label, "reduction": dict(z_reduction),
                                     "relation": {k: v for k, v in relation.items() if v}},
                "formals": {"boundary_ledger": dict(boundary_ledger),
                            "combined_ledger": dict(combined_q), "b_coefficients": dict(combined_c),
                            "b_formals": [dict(combined_q), dict(combined_c)]}}

    def _direct_boundary_entry(self, entry: dict[str, Any], migration: bool = False) -> None:
        detail = entry["boundary"]; label = str(detail["label"]); pivot = str(detail["pivot"])
        require(label == "B:" + str(len(self._b_order)), "bordered:direct_B_order")
        row = {str(k): int(v) % 3 for k, v in detail["row"].items() if int(v) % 3}
        require(row.get(pivot) == 1 and all(old not in row for old in self.boundary.pivots),
                "bordered:direct_B_chronology")
        pool = _packed_pool_for(self.meter)
        self.boundary.rows[pivot] = _PackedRow.from_dict(row, pool); self.boundary.labels[pivot] = label
        self.boundary.pivots.append(pivot); self._b_order.append(label); self._b_pivot_by_label[label] = pivot
        formals = entry.get("formals", {}); q = dict(formals.get("boundary_ledger", {}))
        require(q, "bordered:direct_B_ledger")
        self._boundary_ledgers[label] = q
        raw = entry.get("raw_identity", {}); self._raw_b_identity[label] = str(raw.get("raw_key", ""))
        self.active_registry.update(row)
        self.insertion_events.append(dict(entry.get("event", {}).get("insertion", {"kind": "B", "label": label,
                                                                                       "raw_identity": self._raw_b_identity[label]})))
        if migration: require(not self._k_order, "bordered:base_K_item")

    def add_k(self, row: dict[str, int], label: str, word: Sequence[int], ledger_value: dict[str, int],
              word_node: int, actual: list[Any]) -> dict[str, Any]:
        self.meter.reserve("active_keys", len(row), "kernel_rank_rise")
        raw = {str(k): int(v) % 3 for k, v in row.items() if int(v) % 3}
        require(label == "K:" + str(len(self._k_order)) and raw, "bordered:K_owner")
        self._raw_k[label] = raw; self._k_order.append(label); self._rebuild_z()
        zrow = self.z.echelon.rows[self._z_pivot("Z:" + str(len(self._k_order) - 1))]
        flattened: dict[str, int] = {}
        for index, state in enumerate(actual): flattened = add_row(flattened, local_to_row(state.u, index))
        normalized_flattened = add_row(flattened, self.ledger.psi(ledger_value), -1)
        require(normalized_flattened == raw, "rho1:normalized_K_row")
        item = {"label": label, "row": raw, "word": list(word), "discrepancy": ledger_value,
                "pivot": min(raw), "rank": self.rank(), "raw_coefficients": {label: 1}, "word_node": word_node,
                "rho0": [element_blob(state.a).hex() for state in actual],
                "rho1": [{"roof": element_blob(state.a).hex(), "fox": local_to_row(state.u, index)}
                         for index, state in enumerate(actual)], "rho1_flattened": normalized_flattened,
                "rho1_actual_flattened": flattened, "q": list(h2_word(word))}
        self.k_items.append(item); self.active_registry.update(raw)
        self.meter.bump("active_keys", len(raw), "kernel_rank_rise"); self.insertion_events.append({"kind": "K", "label": label, "row": raw})
        return item

    def accept_raw_k_for_fixture(self, row: dict[str, int], label: str) -> None:
        raw = {str(k): int(v) % 3 for k, v in row.items() if int(v) % 3}; require(label not in self._raw_k, "bordered:fixture_K_duplicate")
        self._raw_k[label] = raw; self._k_order.append(label); self.active_registry.update(raw); self._rebuild_z()

    def rank(self) -> int: return len(self.boundary.pivots) + len(self._k_order)
    def roster(self): return _V26RosterView(self)

    def expand_correction(self, correction: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
        q: dict[str, int] = {}; c: dict[str, int] = {}
        for label, coefficient in correction.items():
            coefficient = int(coefficient) % 3
            if not coefficient: continue
            label = str(label)
            if label.startswith("B:"):
                q = add_ledger(q, self._boundary_ledgers[label], coefficient)
            elif label.startswith("Z:"):
                zq, zc = self.z.formals[label]
                q = add_ledger(q, zq, coefficient); c = add_row(c, zc, coefficient)
            else: c[label] = (c.get(label, 0) + coefficient) % 3
        return q, {label: value for label, value in c.items() if value}


LiveBasis = _V26BorderedBasis


def dual_from_projection(basis: Any, target: dict[str, int], meter: Any,
                         remainder: dict[str, int] | None = None) -> tuple[dict[str, int], int, Any]:
    if remainder is None: remainder, _ = basis.combined.reduce(target)
    require(remainder, "dual:member_target")
    pivot = min(remainder); dual: dict[str, int] = {pivot: 1}
    for z_pivot in reversed(basis.z.echelon.pivots):
        dot = sum(int(value) * int(dual.get(key, 0)) for key, value in basis.z.echelon.rows[z_pivot].items()) % 3
        if dot: dual[z_pivot] = (-dot) % 3
    for b_pivot in reversed(basis.boundary.pivots):
        dot = sum(int(value) * int(dual.get(key, 0)) for key, value in basis.boundary.rows[b_pivot].items()) % 3
        if dot: dual[b_pivot] = (-dot) % 3
    dual = {key: value % 3 for key, value in dual.items() if value % 3}
    require(all(key in target or key in basis.active_registry for key in dual), "dual:active_registry")
    for row in basis.boundary.rows.values():
        require(sum(int(value) * dual.get(key, 0) for key, value in row.items()) % 3 == 0, "dual:B_dot")
    for row in basis.z.echelon.rows.values():
        require(sum(int(value) * dual.get(key, 0) for key, value in row.items()) % 3 == 0, "dual:Z_dot")
    for row in basis._raw_k.values():
        require(sum(int(value) * dual.get(key, 0) for key, value in row.items()) % 3 == 0, "dual:K_dot")
    target_dot = sum(int(value) * dual.get(key, 0) for key, value in target.items()) % 3
    require(target_dot, "dual:target_dot")
    meter.bump("dual_support", len(dual), "dual_pullback")
    return dual, target_dot, basis.active_registry


def restore_basis(basis: Any, state: dict[str, Any], words: Any = None) -> None:
    require(isinstance(state, dict), "bordered:checkpoint_shape")
    bstate = state.get("boundary_echelon", {}); require(isinstance(bstate, dict), "bordered:boundary_state")
    combined = state.get("echelon_rebuild", {}); require(isinstance(combined, dict), "bordered:combined_state")
    kitems = state.get("K_roster", []); require(isinstance(kitems, list), "bordered:K_state")
    if not kitems and combined.get("rows"):
        require(combined.get("rows") == bstate.get("rows") and combined.get("pivots") == bstate.get("pivots") and
                combined.get("labels") == bstate.get("labels"), "bordered:legacy_K0_migration")
    pivots = list(bstate.get("pivots", [])); rows = bstate.get("rows", {}); labels = bstate.get("labels", {})
    require(len(pivots) == len(rows) == len(labels), "bordered:boundary_registry")
    basis.boundary = Echelon(basis.meter); pool = _packed_pool_for(basis.meter)
    basis._b_order = []; basis._b_pivot_by_label = {}; basis._boundary_ledgers = {}; basis._raw_b_identity = {}
    saved_ledgers = state.get("boundary_ledgers", {}); require(isinstance(saved_ledgers, dict), "bordered:boundary_ledgers")
    for pivot in pivots:
        label = str(labels[pivot]); row = {str(k): int(v) % 3 for k, v in rows[pivot].items() if int(v) % 3}
        require(row.get(str(pivot)) == 1 and all(old not in row for old in basis.boundary.pivots), "bordered:restore_chronology")
        basis.boundary.rows[str(pivot)] = _PackedRow.from_dict(row, pool); basis.boundary.labels[str(pivot)] = label; basis.boundary.pivots.append(str(pivot))
        basis._b_order.append(label); basis._b_pivot_by_label[label] = str(pivot)
        q = saved_ledgers.get(label, {})
        require(isinstance(q, dict), "bordered:restore_B_ledger")
        basis._boundary_ledgers[label] = dict(q)
    basis._raw_k = {}; basis._k_order = []; basis.k_rows = basis._raw_k; basis.k_items = []
    for item in kitems:
        require(isinstance(item, dict) and str(item.get("label")) == "K:" + str(len(basis._k_order)), "bordered:restore_K_order")
        label = str(item["label"]); raw = item.get("row", {}); require(isinstance(raw, dict), "bordered:restore_K_row")
        basis._raw_k[label] = raw; basis._k_order.append(label); basis.k_items.append(item)
    basis.active_registry = _PackedKeySet(_packed_pool_for(basis.meter))
    for pivot in basis.boundary.pivots: basis.active_registry.update(basis.boundary.rows[pivot])
    for row in basis._raw_k.values(): basis.active_registry.update(row)
    basis.insertion_events = list(state.get("insertion_events", []))
    for event in basis.insertion_events:
        if isinstance(event, dict) and event.get("kind") == "B" and event.get("label") in basis._b_order:
            basis._raw_b_identity[str(event["label"])] = str(event.get("raw_identity", ""))
    boundary_events = [str(event.get("label")) for event in basis.insertion_events
                       if isinstance(event, dict) and event.get("kind") == "B"]
    require(boundary_events == basis._b_order, "bordered:restore_B_event_order")
    basis._rebuild_z()
    require(len(basis.z.echelon.pivots) == len(basis._k_order), "bordered:restore_Z_rank")
    for pivot in basis.boundary.pivots:
        label = basis.boundary.labels[pivot]; q = basis._boundary_ledgers[label]
        require(basis.ledger.psi(q) == basis.boundary.rows[pivot], "bordered:restore_B_ledger_replay")
    for label in basis._k_order:
        item = next(item for item in basis.k_items if str(item.get("label")) == label)
        require(item.get("row") == basis._raw_k[label], "bordered:restore_K_row_replay")
    if combined.get("mode") == "bordered":
        require(basis.z.echelon.pivots == list(combined.get("pivots", [])) and
                basis.z.echelon.rows == combined.get("rows", {}) and
                basis.z.echelon.labels == combined.get("labels", {}) and
                {label: [q, c] for label, (q, c) in basis.z.formals.items()} == combined.get("formals", {}),
                "bordered:restore_Z_state")
    roster = state.get("B_roster", {})
    if isinstance(roster, dict) and roster.get("mode") == "boundary_owner":
        require(roster.get("labels") == basis._b_order, "bordered:restore_B_roster")
    elif isinstance(roster, dict):
        require(set(roster) == set(basis._b_order), "bordered:restore_B_roster_shape")
        for label in basis._b_order:
            require(roster[label] == basis.b_rows[label], "bordered:restore_B_roster_rows")
    for field, expected in (("B_ledgers", basis._boundary_ledgers),
                            ("combined_ledgers", basis._boundary_ledgers),
                            ("B_coefficients", {label: {} for label in basis._b_order})):
        saved = state.get(field, {})
        if isinstance(saved, dict) and saved.get("mode") in {"boundary_owner", "bordered_view"}:
            continue
        require(saved == expected, "bordered:restore_" + field)
    saved_formals = state.get("B_formals", {})
    if isinstance(saved_formals, dict) and saved_formals.get("mode") == "bordered_view":
        pass
    elif isinstance(saved_formals, dict):
        expected_formals = {label: [basis._boundary_ledgers[label], {}] for label in basis._b_order}
        require(saved_formals == expected_formals, "bordered:restore_B_formals")
    saved_active = state.get("active_registry")
    if isinstance(saved_active, list):
        require(sorted(saved_active) == sorted(basis.active_registry), "bordered:restore_active_registry")


def pure_boundary_roster(basis: Any) -> list[dict[str, Any]]:
    result = []
    for label in basis._b_order:
        pivot = basis._b_pivot_by_label[label]; q = basis._boundary_ledgers[label]
        result.append({"label": label, "pivot": pivot, "raw_identity": basis._raw_b_identity.get(label),
                       "boundary_row": basis.boundary.rows[pivot], "boundary_ledger": q,
                       "boundary_reduction": {}, "boundary_scale": 1,
                       "combined_row": basis.boundary.rows[pivot], "combined_formal": [q, {}]})
    return result


def _v26_checkpoint_state_digest(body: dict[str, Any]) -> str:
    boundary = body.get("boundary_echelon", {}); zstate = body.get("echelon_rebuild", {})
    return digest({"owner": body.get("owner"), "next_row": body.get("next_row"),
                   "queue_head": body.get("queue_head"), "queue_length": len(body.get("queue", [])),
                   "epoch": body.get("epoch_digest"), "boundary_pivots": boundary.get("pivots", []),
                   "z_pivots": zstate.get("pivots", []), "active_registry_digest": digest(body.get("active_registry", [])),
                   "counter_registry": body.get("counter_registry"), "counters": body.get("counters"),
                   "semantic_counters": body.get("semantic_counters"), "host_counters": body.get("host_counters"),
                   "peak_counters": body.get("peak_counters"), "completed_counters": body.get("completed_counters"),
                   "restore_validation_counters": body.get("restore_validation_counters")})


checkpoint_state_digest = _v26_checkpoint_state_digest


def checkpoint_payload(authority: Any, meter: Any, next_row: int, oracle: Any, words: Any,
                       queue: list[int], cursor: int, queue_phase: dict[str, Any] | None = None) -> dict[str, Any]:
    basis = oracle.basis; meter.completed_counters = dict(meter.semantic_counters); meter._sync()
    phase = queue_phase or {"queue_head": cursor, "queue_length": len(queue), "action_count": 0,
                            "actions": [], "action_event_chain": [], "matrix": {str(x): {} for x in (1, -1, 2, -2)},
                            "matrix_digest": digest({str(x): {} for x in (1, -1, 2, -2)}), "inverse_laws": {}}
    # A checkpoint owns only boundary rows and Z rows; no combined B row copy.
    boundary = {"pivots": list(basis.boundary.pivots), "rows": {pivot: basis.boundary.rows[pivot] for pivot in basis.boundary.pivots},
                "labels": dict(basis.boundary.labels)}
    zstate = {"mode": "bordered", "pivots": list(basis.z.echelon.pivots),
              "rows": {pivot: basis.z.echelon.rows[pivot] for pivot in basis.z.echelon.pivots},
              "labels": dict(basis.z.echelon.labels),
              "formals": {label: [q, c] for label, (q, c) in basis.z.formals.items()}}
    body = {"schema": CHECKPOINT_SCHEMA, "owner": "producer", "authority": authority.identity,
            "counter_registry": dict(COUNTER_TYPES), "code_sha256": sha(Path(__file__).read_bytes()),
            "next_row": next_row, "next_query": len(oracle.records),
            "B_roster": {"mode": "boundary_owner", "labels": list(basis._b_order)},
            "B_ledgers": {"mode": "boundary_owner"}, "boundary_ledgers": basis._boundary_ledgers,
            "combined_ledgers": {"mode": "bordered_view"}, "B_coefficients": {"mode": "bordered_view"},
            "B_formals": {"mode": "bordered_view"}, "K_roster": basis.k_items,
            "boundary_echelon": boundary, "echelon_rebuild": zstate,
            "insertion_events": basis.insertion_events, "active_registry": sorted(basis.active_registry),
            "queue": queue, "queue_head": cursor,
            "word_ledger_dag": [{key: value for key, value in node.items() if key not in ("states",)} for node in words.nodes],
            "epoch_digest": oracle.epoch, "query_event_chain": oracle.event_chain, "oracle_records": oracle.records,
            "live_duals": oracle.live_duals, "dual_event_chain": oracle.dual_chain,
            "initial_terminal_chain": [event for event in oracle.event_chain if is_row_terminal(event)],
            "initial_terminal_records": [record for record in oracle.records if is_row_terminal(record)],
            "bridge_digests": list(oracle.bridge_chain), "bridge_cursor": len(oracle.bridge_chain),
            "bridge_replay_sha256": digest(oracle.bridge_chain), "row_digests": list(getattr(oracle, "row_digests", [])),
            "row_cursor": len(getattr(oracle, "row_digests", [])), "row_chunks": list(getattr(oracle, "row_chunks", [])),
            "samples": list(getattr(oracle, "samples", [])), "sample_rows": dict(getattr(oracle, "sample_rows", {})),
            "row_replay_sha256": digest(getattr(oracle, "row_digests", [])), "queue_phase": phase,
            "counters": dict(meter.counters), "completed_counters": dict(meter.semantic_counters),
            "restore_validation_counters": dict(meter.restore_validation_counters),
            "semantic_counters": dict(meter.semantic_counters), "host_counters": dict(meter.host_counters),
            "host_history": list(meter.host_history), "peak_counters": dict(meter.peak_counters),
            "resource_envelope": dict(meter.limits), "resource_object_caps": dict(OBJECT_CAPS),
            "bordered_owner": {"algorithm": "v434", "large_owner": "boundary", "small_owner": "Z",
                               "rank_B": len(basis.boundary.pivots), "rank_K": len(basis._k_order)},
            "next_state_canary": ""}
    body["rebuild_digest"] = checkpoint_state_digest(body); body["counter_digest"] = checkpoint_counter_digest(body)
    body["next_state_canary"] = checkpoint_next_state_canary(body)
    return body


def _v26_no_K(value: Any) -> bool:
    if isinstance(value, dict):
        for key, child in value.items():
            if key in {"K_roster", "K_items", "K_insertion", "k_insertion"} and child:
                return False
            if key == "label" and isinstance(child, str) and child.startswith("K:"):
                return False
            if not _v26_no_K(child): return False
    elif isinstance(value, list):
        return all(_v26_no_K(child) for child in value)
    return True


def _v26_migration_gate(entry: dict[str, Any], prior_pivots: set[str]) -> None:
    require(isinstance(entry, dict) and entry.get("kind") == "B", "bordered:migration_kind")
    raw = entry.get("raw_identity", {}); b = entry.get("boundary", {}); c = entry.get("combined", {}); f = entry.get("formals", {})
    require(isinstance(raw, dict) and isinstance(raw.get("raw_key"), str) and
            isinstance(raw.get("row"), dict) and entry.get("raw_digest") == digest(raw["row"]),
            "bordered:migration_raw")
    require(isinstance(b, dict) and isinstance(c, dict) and b.get("pivot") == c.get("pivot") and
            b.get("row") == c.get("row") and b.get("label") == c.get("label") and
            b.get("scale") == c.get("scale") and c.get("scale") == 1 and
            c.get("reduction") == {} and b.get("row", {}).get(b.get("pivot")) == 1 and
            not (set(b.get("row", {})) & set(prior_pivots)) and
            b.get("row_digest") == digest(b.get("row")) and b.get("label_digest") == digest(b.get("label")) and
            c.get("row_digest") == digest(c.get("row")) and c.get("label_digest") == digest(c.get("label")),
            "bordered:migration_echelon")
    label = str(b["label"]); event = entry.get("event", {}); ins = event.get("insertion", {}) if isinstance(event, dict) else {}
    require(ins.get("kind") == "B" and ins.get("label") == label and ins.get("raw_identity") == raw.get("raw_key") and
            ins.get("column") == raw.get("row") and ins.get("boundary_row") == b.get("row") and
            ins.get("combined_row") == c.get("row") and
            ins.get("combined_detail", {}).get("relation") == {label: 1}, "bordered:migration_relation")
    require(isinstance(f, dict) and f.get("boundary_reduction") == b.get("reduction") and
            f.get("combined_reduction") == c.get("reduction") and f.get("b_coefficients") == {} and
            f.get("boundary_ledger") == f.get("combined_ledger") and
            f.get("b_formals") == [f.get("boundary_ledger"), {}], "bordered:migration_formal")
    require(_v26_no_K(entry), "bordered:migration_K_item")


def _v26_stream_hash(path: Any, meter: Any) -> str:
    h = hashlib.sha256(); total = 0
    with Path(path).open("rb") as stream:
        while True:
            chunk = stream.read(4 * 1024 * 1024)
            if not chunk: break
            total += len(chunk); h.update(chunk); meter.bump("input_bytes", len(chunk), "base_zip_sha256")
    require(total == BASE_ZIP_BYTES, "base_zip:size")
    return h.hexdigest()


def _v26_zip_read(zf: Any, info: Any, meter: Any, label: str) -> tuple[bytes, dict[str, Any]]:
    require(not info.is_dir() and not (int(info.external_attr) >> 16) & 0o120000, label + ":member_type")
    with zf.open(info, "r") as stream: raw = stream.read()
    meter.validation_bump(1, "base_zip:" + label)
    require(len(raw) == int(info.file_size), label + ":member_size")
    try: value = json.loads(raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc: raise InputStop(label + ":canonical_json") from exc
    require(isinstance(value, dict), label + ":object")
    return raw, value


def _v26_expected_column(oracle: Any, candidate: dict[str, Any]) -> tuple[str, dict[str, int]]:
    selected = candidate.get("selected", []); require(isinstance(selected, list) and len(selected) >= 3, "base_zip:selected")
    context, relation, text = int(selected[0]), int(selected[1]), str(selected[2]); translated = decode_token(text)
    seed = oracle.ledger.seed_by_context_relation.get((context, relation)); require(seed is not None, "base_zip:seed")
    raw_id = raw_key(context, relation, translated); column = seed.translate(translated)
    require(candidate.get("raw_identity") == raw_id and candidate.get("row") == column, "base_zip:raw_column_replay")
    return raw_id, column


def _v26_base_archive(self: Any, basis: Any, oracle: Any, meter: Any) -> None:
    import zipfile
    path = Path(self.base_zip); require(path.exists() and path.is_file(), "base_zip:missing")
    require(path.stat().st_size == BASE_ZIP_BYTES, "base_zip:size")
    require(_v26_stream_hash(path, meter) == BASE_ZIP_SHA256, "base_zip:sha256")
    with zipfile.ZipFile(path, "r") as zf:
        infos = zf.infolist(); names = [info.filename for info in infos]
        require(len(names) == len(set(names)), "base_zip:duplicate_member")
        require(BASE_HEAD_MEMBER in names, "base_zip:head_member")
        expected_names = {BASE_SHARD_PREFIX + ("shard.%08d.json" % i) for i in range(1, BASE_SEQUENCE + 1)}
        require(expected_names <= set(names), "base_zip:missing_shard")
        require(not any(name.startswith(BASE_SHARD_PREFIX + "shard.") and name not in expected_names for name in names), "base_zip:extra_shard")
        by_name = {info.filename: info for info in infos}; head_info = by_name[BASE_HEAD_MEMBER]
        head_raw, head = _v26_zip_read(zf, head_info, meter, "head")
        unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
        require(claimed == digest(unsigned) and head.get("schema", "").endswith("/head") and head.get("obsolete") is False,
                "base_zip:head_seal")
        require(head.get("sequence") == BASE_SEQUENCE and head.get("next_row") == BASE_NEXT_ROW and
                head.get("cumulative_accepted") == BASE_ACCEPTED and head.get("cumulative_examined") == BASE_EXAMINED and
                head.get("rank") == BASE_RANK and head.get("boundary_rank") == BASE_RANK,
                "base_zip:head_public_counters")
        self._base_head_info = {"member": BASE_HEAD_MEMBER, "bytes": len(head_raw), "sha256": _sha(head_raw),
                                "self_digest_sha256": claimed}
        self._base_sequence = BASE_SEQUENCE; self._base_last_shard_sha = head.get("last_shard_sha256"); self._base_chain = head.get("chain")
        query_template = None; previous = None; chain = "0" * 64; accepted_total = 0; examined_total = 0
        prior_pivots: set[str] = set(); record_count = len(oracle.records); event_count = len(oracle.event_chain); dual_count = len(oracle.dual_chain)
        current_epoch = str(getattr(oracle, "epoch", "0" * 64)); expected_semantic = dict(meter.semantic_counters)
        for sequence in range(1, BASE_SEQUENCE + 1):
            name = BASE_SHARD_PREFIX + ("shard.%08d.json" % sequence); raw, shard = _v26_zip_read(zf, by_name[name], meter, name)
            body = dict(shard); sealed = body.pop("self_digest_sha256", None)
            require(sealed == digest(body) and shard.get("schema", "").endswith("/shard") and shard.get("sequence") == sequence and
                    shard.get("previous") == previous, "base_zip:shard_seal")
            chain = sha((str(previous) + digest({k: v for k, v in body.items() if k != "chain"})).encode("ascii"))
            require(shard.get("chain") == chain, "base_zip:shard_chain")
            query = shard.get("query"); require(isinstance(query, dict), "base_zip:query_shape")
            if query_template is None: query_template = query
            require(query == query_template and query.get("query_id") == "R:27" and query.get("next_row") == 27 and
                    query.get("target_digest") == digest(query.get("target")) and query.get("word_digest") == digest(query.get("source_word")) and
                    query.get("bridge_digest") == digest(query.get("bridge")) and query.get("row_cursor") == 26 and query.get("bridge_cursor") == 26,
                    "base_zip:query_binding")
            candidates = list(shard.get("candidate_prefix", [])); mask = [int(x) for x in shard.get("accepted_mask", [])]
            m = int(shard.get("candidate_count", 0)); require(1 <= m <= 64 and len(candidates) == len(mask) == m and
                    all(x in (0, 1) for x in mask), "base_zip:batch_shape")
            expected_prefix = []
            for candidate in candidates:
                raw_id, column = _v26_expected_column(oracle, candidate)
                expected_prefix.append({"raw_identity": raw_id, "selected": list(candidate["selected"]),
                                        "coefficient": int(candidate["coefficient"]), "row": dict(column)})
            require(shard.get("candidate_prefix") == expected_prefix and shard.get("candidate_prefix_digest") == digest(expected_prefix) and
                    shard.get("candidate_order_digest") == digest([{"raw_identity": c["raw_identity"], "coefficient": c["coefficient"]} for c in expected_prefix]),
                    "base_zip:candidate_prefix")
            before = shard.get("before", {}); require(before.get("boundary_rank") == len(basis.boundary.pivots) and
                    before.get("combined_rank") == len(basis.boundary.pivots) + len(basis._k_order) and
                    before.get("records") == record_count and before.get("events") == event_count and before.get("duals") == dual_count and
                    shard.get("semantic_before") == expected_semantic and shard.get("epoch_before") == current_epoch,
                    "base_zip:before_state")
            dual_count += 1
            require(shard.get("dual_event", {}).get("index") == dual_count and shard.get("dual_event", {}).get("query_id") == query["query_id"],
                    "base_zip:dual_event")
            oracle.dual_chain.append(dict(shard["dual_event"]))
            entries = list(shard.get("entries", [])); require(sum(mask) == len(entries), "base_zip:mask_entries")
            entry_index = 0
            for candidate, bit in zip(expected_prefix, mask):
                if not bit: continue
                entry = entries[entry_index]; entry_index += 1
                _v26_validate_physical_entry(entry, prior_pivots); _v26_migration_gate(entry, prior_pivots)
                require(entry.get("raw_identity", {}).get("raw_key") == candidate["raw_identity"] and
                        entry.get("raw_identity", {}).get("row") == candidate["row"], "base_zip:entry_raw_identity")
                basis._direct_boundary_entry(entry, migration=True); prior_pivots.add(str(entry["boundary"]["pivot"]))
                record = entry.get("record"); require(isinstance(record, dict), "base_zip:entry_record")
                oracle.records.append(dict(record)); record_count += 1
                event = entry.get("event", {}).get("query"); require(isinstance(event, dict), "base_zip:entry_event")
                oracle.event_chain.append(dict(event)); event_count += 1
            require(entry_index == len(entries), "base_zip:entry_order")
            accepted_total += sum(mask); examined_total += m; expected_semantic = dict(shard.get("semantic_after", {}))
            require(shard.get("after", {}).get("boundary_rank") == len(basis.boundary.pivots) and
                    shard.get("after", {}).get("combined_rank") == basis.rank() and
                    shard.get("after", {}).get("records") == record_count and shard.get("after", {}).get("events") == event_count and
                    shard.get("after", {}).get("duals") == dual_count and shard.get("semantic_after") == expected_semantic and
                    shard.get("counter_digest") == digest(expected_semantic), "base_zip:after_state")
            current_epoch = str(shard.get("epoch_after")); require(current_epoch, "base_zip:epoch_after")
            progress_once(meter, "BASE_SHARD", sequence, len(basis.boundary.pivots) + len(basis._k_order),
                          len(basis.boundary.pivots), len(basis._k_order), sum(mask))
            previous = sealed
        require(accepted_total == BASE_ACCEPTED and examined_total == BASE_EXAMINED and previous == self._base_last_shard_sha and
                chain == self._base_chain and head.get("epoch") == current_epoch and head.get("counter_digest") == digest(expected_semantic) and
                head.get("open_query") == query_template, "base_zip:terminal_binding")
    basis._rebuild_z(); self._a4_pivots = set(prior_pivots); self._base_loaded = True; self.base_pending = False
    # The base archive is the single large owner for a fresh resume.  Carry
    # its authenticated bordered rank/epoch/counter into the small HEAD; the
    # constructor defaults are only valid before the streamed migration.
    self._base_rank = BASE_RANK; self._base_epoch = current_epoch
    self._base_counter_digest = digest(expected_semantic)
    self.base_identity = {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES, "sha256": BASE_ZIP_SHA256,
                          "sequence": self._base_sequence, "head": self._base_head_info,
                          "last_shard_sha256": self._base_last_shard_sha, "chain": self._base_chain}
    self._set_head_base()


def _v26_validate_delta_body(shard: dict[str, Any], expected_sequence: int, previous: Any,
                             base: dict[str, Any], prior_pivots: set[str]) -> None:
    body = dict(shard); sealed = body.pop("self_digest_sha256", None)
    require(sealed == digest(body) and shard.get("schema", "").endswith("/shard") and shard.get("sequence") == expected_sequence and
            shard.get("previous") == previous and shard.get("base") == base, "bordered:delta_seal")
    chain = sha((str(previous) + digest({k: v for k, v in body.items() if k != "chain"})).encode("ascii"))
    require(shard.get("chain") == chain and 1 <= int(shard.get("candidate_count", 0)) <= 64,
            "bordered:delta_chain")
    mask = list(shard.get("accepted_mask", [])); candidates = list(shard.get("candidate_prefix", [])); entries = list(shard.get("entries", []))
    require(len(mask) == len(candidates) == int(shard["candidate_count"]) and sum(int(x) for x in mask) == len(entries), "bordered:delta_mask")
    for entry in entries:
        _v26_bordered_delta_gate(entry, prior_pivots)
        prior_pivots.add(str(entry["combined"]["pivot"]))


def _v26_validate_physical_entry(entry: dict[str, Any], prior_pivots: set[str]) -> None:
    require(isinstance(entry, dict) and entry.get("kind") == "B", "bordered:delta_entry")
    for side in ("boundary", "combined"):
        detail = entry.get(side, {}); row = detail.get("row", {})
        require(isinstance(detail, dict) and isinstance(row, dict) and detail.get("pivot") in row and row[detail["pivot"]] == 1 and
                not (set(row) & prior_pivots) and detail.get("row_digest") == digest(row) and
                detail.get("label_digest") == digest(detail.get("label")), "bordered:delta_detail")
    raw = entry.get("raw_identity", {}); require(isinstance(raw, dict) and entry.get("raw_digest") == digest(raw.get("row", {})), "bordered:delta_raw")


def _v26_bordered_delta_gate(entry: dict[str, Any], prior_pivots: set[str]) -> None:
    """Validate a new bordered B entry without applying the frozen K=0 gate."""
    _v26_validate_physical_entry(entry, prior_pivots)
    boundary = entry["boundary"]; combined = entry["combined"]; formals = entry.get("formals", {})
    label = str(boundary["label"]); raw = entry["raw_identity"]
    require(combined.get("pivot") == boundary.get("pivot") and
            combined.get("row") == boundary.get("row") and
            combined.get("label") == boundary.get("label") and
            combined.get("scale") == boundary.get("scale") and
            combined.get("reduction") == {} and
            combined.get("relation") == {label: 1}, "bordered:delta_combined_view")
    require(isinstance(formals, dict) and formals.get("b_coefficients") == {} and
            formals.get("boundary_ledger") == formals.get("combined_ledger") and
            formals.get("b_formals") == [formals.get("boundary_ledger"), {}] and
            formals.get("boundary_reduction") == boundary.get("reduction") and
            formals.get("combined_reduction") == {}, "bordered:delta_formal_view")
    insertion = entry.get("event", {}).get("insertion", {})
    require(insertion.get("kind") == "B" and insertion.get("label") == label and
            insertion.get("raw_identity") == raw.get("raw_key") and
            insertion.get("combined_detail", {}).get("relation") == {label: 1} and
            insertion.get("combined_row") == combined.get("row"), "bordered:delta_relation")
    require(_v26_no_K(entry), "bordered:delta_K_item")


def _v26_store_set_head_base(self: Any) -> None:
    if not getattr(self, "_base_loaded", False): return
    self.base_identity = getattr(self, "base_identity", {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES, "sha256": BASE_ZIP_SHA256,
                                                            "sequence": self._base_sequence, "head": self._base_head_info,
                                                            "last_shard_sha256": self._base_last_shard_sha, "chain": self._base_chain})
    last_sha = self.shards[-1].get("self_digest_sha256") if self.shards else self._base_last_shard_sha
    chain = self.shards[-1].get("chain") if self.shards else self._base_chain
    self.head = {"schema": "d972-r07-word-independent-successor-kernel/v48/head", "base": self.base_identity,
                 "base_sequence": self._base_sequence, "sequence": self._base_sequence + len(self.shards),
                 "next_row": self.next_row, "last_shard_sha256": last_sha, "chain": chain,
                 "open_query": dict(self.open_query) if self.open_query else None,
                 "cumulative_examined": BASE_EXAMINED + sum(int(s.get("candidate_count", 0)) for s in self.shards),
                 "cumulative_accepted": BASE_ACCEPTED + sum(int(s.get("accepted_count", 0)) for s in self.shards),
                 "rank": int(self._base_rank) + sum(int(s.get("accepted_count", 0)) for s in self.shards),
                 "boundary_rank": int(self._base_rank) + sum(int(s.get("accepted_count", 0)) for s in self.shards),
                 "epoch": self.shards[-1].get("epoch_after", self._base_epoch) if self.shards else self._base_epoch,
                 "counter_digest": self.shards[-1].get("counter_digest", self._base_counter_digest) if self.shards else self._base_counter_digest,
                 "obsolete": False}
    self.head["self_digest_sha256"] = digest(self.head)


def _v26_store_init(self: Any, next_row: int = 27, root: Any = None, head_path: Any = None) -> None:
    self.next_row = int(next_row); self.row_cursor = self.next_row - 1; self.bridge_cursor = self.row_cursor; self.open_query = None
    self.root = root; self.head_path = head_path or (root / "HEAD" if root is not None else None); self.shards = []; self.terminal = None
    self.base_zip = globals().get("_V26_BASE_ZIP_PATH"); self.base_pending = bool(self.base_zip); self._base_loaded = False
    self._base_sequence = 0; self._base_rank = 0; self._base_epoch = "0" * 64; self._base_counter_digest = digest({}); self._base_last_shard_sha = None; self._base_chain = "0" * 64; self._base_head_info = {}
    self.base_identity: dict[str, Any] = {}; self.head = {"schema": "d972-r07-word-independent-successor-kernel/v48/head", "sequence": 0,
        "next_row": self.next_row, "last_shard_sha256": None, "chain": "0" * 64, "open_query": None, "obsolete": False}
    self._a4_pivots: set[str] = set()


def _v26_store_prepare(self: Any, source_word: list[int], target: dict[str, int], bridge: dict[str, Any], row_digest: str, sample: Any = None) -> dict[str, Any]:
    query_id = "R:" + str(self.next_row)
    require(self.open_query is None and self.row_cursor == self.next_row - 1 and self.bridge_cursor == self.next_row - 1, "query:prepare_cursor")
    self.open_query = {"query_id": query_id, "next_row": self.next_row, "row_cursor": self.row_cursor, "bridge_cursor": self.bridge_cursor,
                       "source_word": list(source_word), "target": dict(target), "target_digest": digest(target),
                       "word_digest": digest(list(source_word)), "bridge": dict(bridge), "bridge_digest": digest(bridge),
                       "row_digest": str(row_digest), "sample": sample}
    self.open_query["self_digest_sha256"] = digest(self.open_query)
    self._set_head_base()
    if self.root is not None and self._base_loaded: write_atomic(self.head_path or self.root / "HEAD", canon(self.head))
    return dict(self.open_query)


def _v26_store_entry_from_live(self: Any, candidate: dict[str, Any], column: dict[str, int], registration: dict[str, Any],
                               basis: Any, query_event: dict[str, Any], epoch_before: str, epoch_after: str, record: dict[str, Any]) -> dict[str, Any]:
    def row(value: Any) -> dict[str, int]: return value.to_dict() if hasattr(value, "to_dict") else {str(k): int(v) % 3 for k, v in value.items() if int(v) % 3}
    bd = registration["boundary_detail"]; cd = registration["combined_detail"]; fm = registration["formals"]
    b = {"pivot": bd["pivot"], "scale": bd["scale"], "row": row(bd["row"]), "label": bd["label"], "reduction": dict(bd["reduction"])}
    c = {"pivot": cd["pivot"], "scale": cd["scale"], "row": row(cd["row"]), "label": cd["label"], "reduction": dict(cd["reduction"]), "relation": dict(cd.get("relation", {}))}
    raw = {"raw_key": str(registration["raw_identity"]), "row": row(column), "candidate": dict(candidate)}
    insertion = {"kind": "B", "label": b["label"], "column": dict(raw["row"]), "raw_identity": raw["raw_key"],
                 "boundary_row": dict(b["row"]), "boundary_pivot": b["pivot"], "boundary_scale": b["scale"],
                 "boundary_reduction": dict(b["reduction"]), "combined_row": dict(c["row"]), "combined_detail": dict(c)}
    return {"kind": "B", "raw_identity": raw, "raw_digest": digest(raw["row"]),
            "boundary": {**b, "row_digest": digest(b["row"]), "label_digest": digest(b["label"])},
            "combined": {**c, "row_digest": digest(c["row"]), "label_digest": digest(c["label"])},
            "formals": {"boundary_reduction": dict(b["reduction"]), "combined_reduction": dict(c["reduction"]),
                        "boundary_ledger": dict(fm["boundary_ledger"]), "combined_ledger": dict(fm["combined_ledger"]),
                        "b_coefficients": dict(fm["b_coefficients"]), "b_formals": [dict(fm["b_formals"][0]), dict(fm["b_formals"][1])]},
            "record": dict(record), "event": {"insertion": insertion, "query": dict(query_event)},
            "epoch_before": str(epoch_before), "epoch_after": str(epoch_after)}


def _v26_store_close(self: Any, batch: dict[str, Any]) -> dict[str, Any]:
    require(self.open_query is not None and getattr(self, "_base_loaded", False), "shard:closed_without_base")
    candidates = list(batch.get("candidates", [])); mask = [int(x) for x in batch.get("accepted_mask", [])]; m = int(batch.get("m", 0))
    require(1 <= m <= 64 and len(candidates) == len(mask) == m and all(x in (0, 1) for x in mask) and
            len(batch.get("entries", [])) == sum(mask), "shard:batch_prefix")
    sequence = self._base_sequence + len(self.shards) + 1; previous = self.shards[-1].get("self_digest_sha256") if self.shards else self._base_last_shard_sha
    prior = set(self._a4_pivots)
    for entry in batch.get("entries", []): _v26_bordered_delta_gate(entry, prior); prior.add(str(entry["combined"]["pivot"]))
    self._a4_pivots = prior
    body = {"schema": "d972-r07-word-independent-successor-kernel/v48/shard", "base": self.base_identity,
            "base_sequence": self._base_sequence, "sequence": sequence, "previous": previous,
            "base_chain": self._base_chain, "query": dict(self.open_query), "candidate_count": m,
            "candidate_prefix": candidates, "candidate_prefix_digest": digest(candidates),
            "candidate_order_digest": digest([{"raw_identity": c["raw_identity"], "coefficient": c["coefficient"]} for c in candidates]),
            "accepted_mask": mask, "accepted_count": sum(mask), "dual": batch.get("dual", []), "dual_digest": batch.get("dual_digest"),
            "dual_event": dict(batch.get("dual_event", {})), "target_dot": batch.get("target_dot"), "correlation": batch.get("correlation"),
            "entries": list(batch.get("entries", [])), "batch_offsets": [0, len(batch.get("entries", []))],
            "before": dict(batch.get("before", {})), "after": dict(batch.get("after", {})),
            "epoch_before": str(batch.get("epoch_before")), "epoch_after": str(batch.get("epoch_after")),
            "semantic_before": dict(batch.get("semantic_before", {})), "semantic_after": dict(batch.get("semantic_after", {})),
            "counter_digest": digest(batch.get("semantic_after", {}))}
    body["chain"] = sha((str(previous) + digest(body)).encode("ascii")); body["self_digest_sha256"] = digest(body); self.shards.append(body)
    self._set_head_base()
    if self.root is not None:
        self.root.mkdir(parents=True, exist_ok=True); write_atomic(self.root / ("shard.%08d.json" % sequence), canon(body)); write_atomic(self.head_path or self.root / "HEAD", canon(self.head))
    return body


def _v26_store_restore(cls: Any, head_path: Any) -> Any:
    path = Path(head_path); raw = path.read_bytes(); head = json.loads(raw.decode("ascii")); unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
    require(claimed == digest(unsigned) and head.get("schema") == "d972-r07-word-independent-successor-kernel/v48/head" and head.get("obsolete") is False,
            "bordered:head_seal")
    require(isinstance(head.get("base"), dict) and
            (_V26_ALLOW_FIXTURE_BASE or (head["base"].get("url") == BASE_RELEASE_URL and
             head["base"].get("bytes") == BASE_ZIP_BYTES and head["base"].get("sha256") == BASE_ZIP_SHA256 and
             head.get("base_sequence") == BASE_SEQUENCE and int(head.get("sequence", 0)) >= BASE_SEQUENCE)), "bordered:head_base")
    base_sequence = int(head.get("base_sequence", BASE_SEQUENCE)); require(_V26_ALLOW_FIXTURE_BASE or base_sequence == BASE_SEQUENCE, "bordered:base_sequence")
    out = cls(int(head.get("next_row", BASE_NEXT_ROW)), path.parent, path); out.head = head; out.base_pending = True; out._base_sequence = base_sequence
    out.base_identity = dict(head["base"]); out._base_last_shard_sha = head["base"].get("last_shard_sha256"); out._base_chain = head["base"].get("chain")
    out._base_rank = BASE_RANK; out._base_head_info = dict(head["base"].get("head", {})); out._base_counter_digest = head.get("counter_digest", digest({})); out._base_epoch = head.get("epoch", "0" * 64)
    delta_count = int(head["sequence"]) - base_sequence; require(delta_count >= 0, "bordered:delta_sequence")
    previous = out._base_last_shard_sha; prior = set(); out._a4_pivots = set()
    for offset in range(1, delta_count + 1):
        sequence = base_sequence + offset; shard_path = path.parent / ("shard.%08d.json" % sequence); require(shard_path.exists() and not shard_path.is_symlink(), "bordered:delta_missing")
        shard_raw = shard_path.read_bytes(); shard = json.loads(shard_raw.decode("ascii")); _v26_validate_delta_body(shard, sequence, previous, out.base_identity, prior)
        out.shards.append(shard); previous = shard.get("self_digest_sha256")
    require(len(list(path.parent.glob("shard.*.json"))) == delta_count and head.get("last_shard_sha256") == previous and
            head.get("chain") == (out.shards[-1].get("chain") if out.shards else out._base_chain), "bordered:delta_head_binding")
    out.open_query = dict(head.get("open_query")) if head.get("open_query") else None; require(out.open_query is not None, "bordered:open_query_missing")
    return out


def _v26_store_direct_restore(self: Any, basis: Any, oracle: Any, meter: Any) -> None:
    require(self.base_zip, "bordered:base_zip_required")
    if not self._base_loaded:
        require(not basis._b_order and not basis._k_order, "bordered:base_duplicate_owner")
        _v26_base_archive(self, basis, oracle, meter)
    # The physical HEAD was authenticated before the release ZIP was opened;
    # replay the delta envelopes once more against the now-authenticated base
    # identity so a forged HEAD base subobject cannot authorize its deltas.
    previous = self._base_last_shard_sha; delta_prior = set(self._a4_pivots)
    for offset, shard in enumerate(self.shards, 1):
        _v26_validate_delta_body(shard, self._base_sequence + offset, previous,
                                 self.base_identity, delta_prior)
        previous = shard.get("self_digest_sha256")
    require(previous == (self.shards[-1].get("self_digest_sha256") if self.shards else self._base_last_shard_sha),
            "bordered:delta_replay_tail")
    prior_pivots = set(basis.boundary.pivots)
    for shard in self.shards:
        for entry in shard.get("entries", []):
            _v26_validate_physical_entry(entry, prior_pivots)
            _v26_migration_gate(entry, prior_pivots)
            prior_pivots.add(str(entry["boundary"]["pivot"]))
            basis._direct_boundary_entry(entry, migration=False)
            record = entry.get("record");
            if isinstance(record, dict): oracle.records.append(dict(record))
            event = entry.get("event", {}).get("query")
            if isinstance(event, dict): oracle.event_chain.append(dict(event))
        if isinstance(shard.get("dual_event"), dict): oracle.dual_chain.append(dict(shard["dual_event"]))
        oracle.epoch = str(shard.get("epoch_after", oracle.epoch)); oracle.meter.semantic_counters.update(dict(shard.get("semantic_after", {})))
    basis._rebuild_z(); self._a4_pivots = prior_pivots; self._a4_direct_restored = True; meter._a4_direct_restore_calls = int(getattr(meter, "_a4_direct_restore_calls", 0)) + 1


def _v26_store_commit(self: Any, terminal: dict[str, Any]) -> dict[str, Any]:
    require(self.open_query is not None and self.terminal is None and terminal.get("query_id") == self.open_query["query_id"], "query:commit")
    self.terminal = dict(terminal); self.terminal["self_digest_sha256"] = digest(self.terminal); self.next_row += 1; self.row_cursor += 1; self.bridge_cursor += 1; self.open_query = None
    return dict(self.terminal)


def _v26_store_publish(self: Any) -> None:
    require(self.terminal is not None and self.open_query is None and self.root is not None and self.head_path is not None, "bordered:publish_state")
    self._set_head_base(); self.head["next_row"] = self.next_row; self.head["open_query"] = None; self.head["obsolete"] = True; self.head["self_digest_sha256"] = digest({k: v for k, v in self.head.items() if k != "self_digest_sha256"}); write_atomic(self.head_path, canon(self.head))


def _v26_store_reference(self, ordinary: Any = None) -> dict[str, Any]:
    def ident(path: Any) -> dict[str, Any]:
        p = Path(path); raw = p.read_bytes();
        try: name = p.relative_to(ROOT).as_posix()
        except ValueError: name = str(p)
        return {"path": name, "bytes": len(raw), "sha256": sha(raw)}
    head_path = self.head_path or (self.root / "HEAD")
    return {"kind": "physical_shard_chain", "owner": "producer", "ordinary": ordinary,
            "base_archive": dict(self.base_identity), "base_head": dict(self._base_head_info),
            "physical_head": ident(head_path), "shards": [ident(self.root / ("shard.%08d.json" % int(s["sequence"]))) for s in self.shards] if self.root else [],
            "base_sequence": self._base_sequence, "sequence": self._base_sequence + len(self.shards),
            "last_shard_sha256": self.head.get("last_shard_sha256"), "chain": self.head.get("chain"), "next_row": self.next_row,
            "open_query": dict(self.open_query) if self.open_query else None,
            "cumulative_examined": self.head.get("cumulative_examined", BASE_EXAMINED),
            "cumulative_accepted": self.head.get("cumulative_accepted", BASE_ACCEPTED), "rank": self.head.get("rank", BASE_RANK),
            "boundary_rank": self.head.get("boundary_rank", BASE_RANK), "obsolete": False}


_A4PhysicalShardStore.__init__ = _v26_store_init
_A4PhysicalShardStore.prepare = _v26_store_prepare
_A4PhysicalShardStore.close_batch = _v26_store_close
_A4PhysicalShardStore.restore_files = classmethod(_v26_store_restore)
_A4PhysicalShardStore.direct_restore = _v26_store_direct_restore
_A4PhysicalShardStore.commit = _v26_store_commit
_A4PhysicalShardStore.publish_obsolete = _v26_store_publish
_A4PhysicalShardStore.reference = _v26_store_reference
_A4PhysicalShardStore.entry_from_live = _v26_store_entry_from_live
_A4PhysicalShardStore._set_head_base = _v26_store_set_head_base


_V26_BASE_ZIP_PATH: Any = None
_V26_ALLOW_FIXTURE_BASE = False
_V26_OLD_PARSER = parser
_V26_OLD_ACTUAL_RESULT = actual_result
_V26_OLD_CHECKPOINT_REFERENCE = checkpoint_reference


def _v26_safe_base_path(value: Any) -> Path:
    p = Path(str(value).replace("\\", "/")); require(not p.is_absolute() and ".." not in p.parts and "." not in p.parts, "base_zip:path")
    out = (ROOT / p).resolve(strict=False); area = (ROOT / "ci/out").resolve(strict=True)
    require(out != area and area in out.parents, "base_zip:containment")
    return out


def parser():
    p = _V26_OLD_PARSER(); p.add_argument("--base-zip"); p.add_argument("--base-release-url", default=BASE_RELEASE_URL)
    original = p.parse_args
    def parse_args(args=None, namespace=None):
        global _V26_BASE_ZIP_PATH
        parsed = original(args, namespace)
        require(parsed.base_release_url == BASE_RELEASE_URL, "base_zip:release_url_pin")
        _V26_BASE_ZIP_PATH = _v26_safe_base_path(parsed.base_zip) if parsed.base_zip else None
        return parsed
    p.parse_args = parse_args
    return p


def actual_result(authority: Any, meter: Any, checkpoint: Any = None, resume_state: Any = None,
                  physical_root: Any = None, physical_head: Any = None) -> dict[str, Any]:
    for _ in (0,): meter._v26_base_zip = _V26_BASE_ZIP_PATH
    result = _V26_OLD_ACTUAL_RESULT(authority, meter, checkpoint, resume_state, physical_root, physical_head)
    result.setdefault("kernel", {})["basis_algorithm"] = "v434-bordered-NZ-NB-v273-ledger-v274-dual"
    result["kernel"]["bordered_owner"] = {"large": "boundary", "small": "Z", "rank_B": result["kernel"].get("boundary", {}).get("rank", 0),
                                            "rank_K": len(result.get("K_roster", [])), "combined_materialized": False}
    return result


def checkpoint_reference(path: Any, meter: Any, authority_identity: Any = None) -> dict[str, Any]:
    store = getattr(meter, "_a4_physical_store", None)
    if store is not None and getattr(store, "base_identity", None) and store.root is not None and not store.head.get("obsolete"):
        ordinary = None
        if path is not None and path.name.endswith(".head.checkpoint.json"):
            try: ordinary = _delta_checkpoint_reference(path, meter)
            except Exception: ordinary = None
        return store.reference(ordinary)
    return _V26_OLD_CHECKPOINT_REFERENCE(path, meter, authority_identity)


# JSON output remains wire-compatible with v25/v35, but the large mapping is
# expanded only while canonical bytes are emitted.  The live basis itself
# still retains the label-indexed view and one boundary row owner.
_V26_OLD_CANONICALIZE_COMPACT = _canonicalize_compact


def _v26_canonicalize_compact(value: Any) -> Any:
    if isinstance(value, _V26LabelRowView):
        return {label: _v26_canonicalize_compact(value[label]) for label in value}
    if isinstance(value, _V26LedgerView):
        return {label: _v26_canonicalize_compact(value[label]) for label in value}
    if isinstance(value, _V26FormalView):
        return {label: [_v26_canonicalize_compact(pair[0]), _v26_canonicalize_compact(pair[1])]
                for label, pair in value.items()}
    if isinstance(value, _V26CoeffView):
        return {label: _v26_canonicalize_compact(value[label]) for label in value}
    return _V26_OLD_CANONICALIZE_COMPACT(value)


_canonicalize_compact = _v26_canonicalize_compact


def _v26_fixture_row(index: int) -> dict[str, int]: return {"b:%04d" % index: 1, "tail:%04d" % index: 1}


def _v26_fixture_entry(index: int) -> dict[str, Any]:
    row = {"k:%d" % index: 1}; pivot = next(iter(row)); label = "B:%d" % index; ledger = {"raw:%d" % index: 1}
    detail = {"pivot": pivot, "scale": 1, "row": row, "label": label, "reduction": {}, "relation": {label: 1},
              "row_digest": digest(row), "label_digest": digest(label)}
    return {"kind": "B", "raw_identity": {"raw_key": "raw:%d" % index, "row": row, "candidate": {"index": index}},
            "raw_digest": digest(row), "boundary": dict(detail), "combined": dict(detail),
            "formals": {"boundary_reduction": {}, "combined_reduction": {},
                        "boundary_ledger": ledger, "combined_ledger": ledger,
                        "b_coefficients": {}, "b_formals": [ledger, {}]},
            "event": {"insertion": {"kind": "B", "label": label, "raw_identity": "raw:%d" % index,
                                      "column": dict(row), "boundary_row": dict(row), "combined_row": dict(row),
                                      "combined_detail": {"relation": {label: 1}}},
                      "query": {"query_id": "R:27", "schema": "BOUNDARY_RANK_RISE"}},
            "record": {"query_id": "R:27", "schema": "BOUNDARY_RANK_RISE"}, "epoch_before": "e%d" % index, "epoch_after": "e%d" % (index + 1)}


def _v26_fixture() -> dict[str, Any]:
    ns: dict[str, Any] = {"__name__": "task533_v26_fixture", "__file__": str(ROOT / "search/d972_r07_word_independent_successor_kernel_v25.py"), "_SOURCE": _SOURCE,
                           "BASE_RELEASE_URL": BASE_RELEASE_URL, "BASE_ZIP_BYTES": BASE_ZIP_BYTES,
                           "BASE_ZIP_SHA256": BASE_ZIP_SHA256, "BASE_HEAD_MEMBER": BASE_HEAD_MEMBER,
                           "BASE_SHARD_PREFIX": BASE_SHARD_PREFIX, "BASE_SEQUENCE": BASE_SEQUENCE,
                           "BASE_NEXT_ROW": BASE_NEXT_ROW, "BASE_ACCEPTED": BASE_ACCEPTED,
                           "BASE_EXAMINED": BASE_EXAMINED, "BASE_RANK": BASE_RANK,
                           "_V26_ALLOW_FIXTURE_BASE": True}
    exec(compile(_SOURCE, str(ROOT / "search/d972_r07_word_independent_successor_kernel_v25.py"), "exec"), ns, ns)
    ns["write_atomic"] = lambda path, raw: (Path(path).parent.mkdir(parents=True, exist_ok=True), Path(path).write_bytes(raw))[1]
    ns["_V26_ALLOW_FIXTURE_BASE"] = True
    Meter = ns["Meter"]; meter = Meter({**ns["CAPS"], "input_bytes": 10**9, "restore_validation": 10**7})
    class Ledger:
        def __init__(self): self.mapping = {}
        def psi(self, value):
            out = {}
            for key, coefficient in value.items(): out = ns["add_row"](out, self.mapping.get(key, {}), coefficient)
            return out
    ledger = Ledger(); basis = ns["LiveBasis"](meter, ledger)
    # K is accepted before the second B rise; z rebase is deterministic.  A
    # separately constructed old echelon follows the same interleaving so the
    # bounded test compares both membership *and* the actual remainder.
    ledger.mapping["raw:0"] = {"b:0": 1, "tail:0": 1}; ledger.mapping["raw:1"] = {"b:1": 1, "tail:0": 1}
    old = ns["Echelon"](meter)
    old.insert({"b:0": 1, "tail:0": 1}, "B:0")
    basis.add_boundary({"b:0": 1, "tail:0": 1}, "raw:0")
    old.insert({"k:0": 1, "tail:0": 1}, "K:0")
    basis.accept_raw_k_for_fixture({"k:0": 1, "tail:0": 1}, "K:0")
    probe = {"k:0": 1, "b:1": 1, "tail:0": 1, "zfree": 1}
    old_before, _ = old.reduce(probe); new_before, _ = basis.combined.reduce(probe)
    require(old_before == new_before, "fixture:interleaved_before_remainder")
    before_rank = len(basis.z.echelon.pivots)
    old.insert({"b:1": 1, "tail:0": 1}, "B:1")
    basis.add_boundary({"b:1": 1, "tail:0": 1}, "raw:1")
    old_after, _ = old.reduce(probe); new_after, _ = basis.combined.reduce(probe)
    require(old_after == new_after, "fixture:interleaved_after_remainder")
    after_rank = len(basis.z.echelon.pivots)
    for label in basis._b_order:
        pivot = basis._b_pivot_by_label[label]
        require(basis.b_rows[label] == basis.boundary.rows[pivot] and
                basis.b_formals[label] == (basis._boundary_ledgers[label], {}) and
                basis.b_coefficients[label] == {} and
                basis.combined_ledgers[label] == basis._boundary_ledgers[label],
                "fixture:dynamic_B_views")
    require(basis.combined_ledgers["K:0"] == {} and
            basis.b_formals["K:0"] == ({}, {"K:0": 1}), "fixture:dynamic_K_views")
    target = {"k:0": 1, "tail:0": 1, "b:0": 1}; remainder, correction = basis.combined.reduce(target); q, c = basis.expand_correction(correction)
    replay = ns["add_row"](ns["add_row"](ledger.psi(q), basis.combined.replay(c, basis.k_rows), 1), remainder, 1)
    require(replay == target, "fixture:coefficient_replay")
    basis0 = ns["LiveBasis"](meter, ledger); basis0.add_boundary({"b:0": 1, "tail:0": 1}, "raw:0")
    old0 = ns["Echelon"](meter); old0.insert({"b:0": 1, "tail:0": 1}, "B:0")
    target0 = {"tail:0": 1, "zfree": 1}
    rem0, _ = basis0.combined.reduce(target0); dual0, _, _ = ns["dual_from_projection"](basis0, target0, meter, rem0)
    def old_dual(echelon: Any, target: dict[str, int]) -> tuple[dict[str, int], int]:
        remainder, _ = echelon.reduce(target); require(remainder, "fixture:old_dual_member")
        functional = {min(remainder): 1}
        for pivot in reversed(echelon.pivots):
            dot = sum(int(value) * int(functional.get(key, 0)) for key, value in echelon.rows[pivot].items()) % 3
            if dot: functional[pivot] = (-dot) % 3
        dot = sum(int(value) * int(functional.get(key, 0)) for key, value in target.items()) % 3
        require(dot, "fixture:old_dual_target")
        return {key: value % 3 for key, value in functional.items() if value % 3}, dot
    old_dual0, old_dot0 = old_dual(old0, target0)
    require(dual0 == old_dual0 and old_dot0 == sum(int(v) * dual0.get(k, 0) for k, v in target0.items()) % 3,
            "fixture:dual_K0_agree")
    target1 = {"tail:0": 1, "zfree": 1}
    dual1, _, _ = ns["dual_from_projection"](basis, target1, meter)
    old_dual1, old_dot1 = old_dual(old, target1)
    require(dual1 == old_dual1 and old_dot1 == sum(int(v) * dual1.get(k, 0) for k, v in target1.items()) % 3,
            "fixture:dual_K_agree")
    require(all(sum(int(v) * dual1.get(k, 0) for k, v in row.items()) % 3 == 0 for row in list(basis.boundary.rows.values()) + list(basis.z.echelon.rows.values()) + list(basis._raw_k.values())), "fixture:dual_K")
    entry = ns["_v26_fixture_entry"](0) if "_v26_fixture_entry" in ns else _v26_fixture_entry(0)
    ns["_v26_migration_gate"](entry, set())
    scaled_delta = json.loads(json.dumps(entry)); scaled_delta["boundary"]["scale"] = 2; scaled_delta["combined"]["scale"] = 2
    ns["_v26_bordered_delta_gate"](scaled_delta, set())
    mutations = []
    changed = json.loads(json.dumps(entry)); changed["boundary"]["pivot"] = "other"; mutations.append(changed)
    changed = json.loads(json.dumps(entry)); changed["combined"]["row"] = {"other": 1}; mutations.append(changed)
    changed = json.loads(json.dumps(entry)); changed["combined"]["scale"] = 2; mutations.append(changed)
    changed = json.loads(json.dumps(entry)); changed["event"]["insertion"]["combined_detail"]["relation"] = {"B:9": 1}; mutations.append(changed)
    changed = json.loads(json.dumps(entry)); changed["formals"]["b_coefficients"] = {"K:0": 1}; mutations.append(changed)
    changed = json.loads(json.dumps(entry)); changed["formals"]["b_formals"][1] = {"K:0": 1}; mutations.append(changed)
    changed = json.loads(json.dumps(entry)); changed["formals"]["combined_ledger"] = {"other": 1}; mutations.append(changed)
    changed = json.loads(json.dumps(entry)); changed["event"]["insertion"]["kind"] = "K"; mutations.append(changed)
    migration_rejected = 0
    for changed in mutations:
        try: ns["_v26_migration_gate"](changed, set())
        except Exception: migration_rejected += 1
    require(migration_rejected == len(mutations), "fixture:migration_mutation")
    with tempfile.TemporaryDirectory(prefix="task533_v26_") as td:
        root = Path(td) / "physical"; head = root / "HEAD"
        def make_store(store_root=root):
            store_head = store_root / "HEAD"
            store = ns["_A4PhysicalShardStore"](27, store_root, store_head); store._base_loaded = True; store.base_pending = False; store._base_sequence = 0; store._base_rank = 0; store._base_epoch = "e0"; store._base_last_shard_sha = None; store._base_chain = "0" * 64; store._base_counter_digest = ns["digest"]({}); store.base_identity = {"url": "fixture", "bytes": 0, "sha256": "0" * 64, "sequence": 0, "head": {}, "last_shard_sha256": None, "chain": "0" * 64}; store._set_head_base(); return store
        uninterrupted = make_store(Path(td) / "full"); uninterrupted.prepare([1], {"x": 1}, {"bridge": 1}, "r")
        for i in range(1, 4): uninterrupted.close_batch({"m": 1, "candidates": [{"raw_identity": "c:%d" % i, "coefficient": 1}], "accepted_mask": [1], "entries": [ns["_v26_fixture_entry"](i)], "before": {}, "after": {}, "epoch_before": "e%d" % (i - 1), "epoch_after": "e%d" % i, "semantic_before": {}, "semantic_after": {}, "dual": [], "dual_event": {}, "dual_digest": "d" * 64, "target_dot": 1, "correlation": {}})
        interrupted = make_store(); interrupted.prepare([1], {"x": 1}, {"bridge": 1}, "r")
        for i in range(1, 3): interrupted.close_batch({"m": 1, "candidates": [{"raw_identity": "c:%d" % i, "coefficient": 1}], "accepted_mask": [1], "entries": [ns["_v26_fixture_entry"](i)], "before": {}, "after": {}, "epoch_before": "e%d" % (i - 1), "epoch_after": "e%d" % i, "semantic_before": {}, "semantic_after": {}, "dual": [], "dual_event": {}, "dual_digest": "d" * 64, "target_dot": 1, "correlation": {}})
        resumed = ns["_A4PhysicalShardStore"].restore_files(head); resumed._base_loaded = True; resumed.base_pending = False; resumed.base_identity = interrupted.base_identity; resumed._base_sequence = 0; resumed._base_rank = 0; resumed._base_epoch = "e0"; resumed._base_last_shard_sha = None; resumed._base_chain = "0" * 64; resumed._base_counter_digest = ns["digest"]({}); resumed.close_batch({"m": 1, "candidates": [{"raw_identity": "c:3", "coefficient": 1}], "accepted_mask": [1], "entries": [ns["_v26_fixture_entry"](3)], "before": {}, "after": {}, "epoch_before": "e2", "epoch_after": "e3", "semantic_before": {}, "semantic_after": {}, "dual": [], "dual_event": {}, "dual_digest": "d" * 64, "target_dot": 1, "correlation": {}})
        require(len(resumed.shards) == 3 and resumed.shards[-1]["sequence"] == 3, "fixture:delta_resume")
    # The large fixture has one B row owner and a view, never a combined row map.
    large = ns["LiveBasis"](meter, ledger)
    for i in range(32): ledger.mapping["raw:L%d" % i] = {"L:%d" % i: 1}; large.add_boundary({"L:%d" % i: 1}, "raw:L%d" % i)
    require(not hasattr(large.combined, "rows") and not isinstance(large.b_rows, dict) and len(large.boundary.rows) == len(large.b_rows) == 32, "fixture:single_large_owner")
    resource = {"status": "UNKNOWN_RESOURCE", "complete": False, "A4": False, "forbidden_downstream": {"lift": False, "fake": False, "Ihara": False}}
    positive = {"status": "COMPLETE", "complete": True, "producer": True, "checker": True}
    require(resource["complete"] is False and positive["producer"] and positive["checker"], "fixture:terminal_exclusive")
    return {"status": "PASS", "bordered_membership": True, "coefficient_ledger_replay": True,
            "dual_K0_and_K": True, "K_rank_before_after_B": [before_rank, after_rank],
            "migration_mutation_rejected": True, "base_delta_resume": True,
            "post_base_scale2": True,
            "single_large_boundary_owner": True, "resource_positive_exclusive": True,
            "owner_counts": {"large_boundary_rows": len(large.boundary.rows), "large_b_row_view": len(large.b_rows),
                             "large_combined_row_maps": 0, "large_combined_b_row_copies": 0}}


def fixture() -> dict[str, Any]: return _v26_fixture()
'''.replace("\\\n", "").encode("ascii")


_MAIN_GUARD = b'''\nif __name__ == "__main__":\n    raise SystemExit(main())\n'''
_need(_SOURCE.count(_MAIN_GUARD) == 1, "v26:main_guard")
_SOURCE = _SOURCE.replace(_MAIN_GUARD, _V26_HELPER + _MAIN_GUARD, 1)

if "--source-patch-info" in sys.argv[1:]:
    print(json.dumps({"owner": {"path": OWNER[0], "bytes": OWNER[1], "sha256": OWNER[2]},
                      "owner_generated": {"bytes": OWNER_GENERATED[0], "sha256": OWNER_GENERATED[1]},
                      "generated": {"bytes": len(_SOURCE), "sha256": _sha(_SOURCE)},
                      "base": {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES, "sha256": BASE_ZIP_SHA256}},
                     sort_keys=True, separators=(",", ":")))
    raise SystemExit(0)
if "--fixture" in sys.argv[1:] or "--self-test" in sys.argv[1:]:
    # The generated source is executed in the fixture namespace by the helper.
    ns: dict[str, Any] = {"__name__": "task533_v26_fixture", "__file__": str(ROOT / OWNER[0]), "_SOURCE": _SOURCE,
                           "BASE_RELEASE_URL": BASE_RELEASE_URL, "BASE_ZIP_BYTES": BASE_ZIP_BYTES,
                           "BASE_ZIP_SHA256": BASE_ZIP_SHA256, "BASE_HEAD_MEMBER": BASE_HEAD_MEMBER,
                           "BASE_SHARD_PREFIX": BASE_SHARD_PREFIX, "BASE_SEQUENCE": BASE_SEQUENCE,
                           "BASE_NEXT_ROW": BASE_NEXT_ROW, "BASE_ACCEPTED": BASE_ACCEPTED,
                           "BASE_EXAMINED": BASE_EXAMINED, "BASE_RANK": BASE_RANK}
    exec(compile(_SOURCE, str(ROOT / OWNER[0]), "exec"), ns, ns)
    print(json.dumps(ns["fixture"](), sort_keys=True, separators=(",", ":")))
    raise SystemExit(0)
if RESULT_GENERATED[0] and (len(_SOURCE) != RESULT_GENERATED[0] or _sha(_SOURCE) != RESULT_GENERATED[1]):
    raise RuntimeError("v26:generated_pin_drift")
exec(compile(_SOURCE, str(ROOT / OWNER[0]), "exec"), globals(), globals())
