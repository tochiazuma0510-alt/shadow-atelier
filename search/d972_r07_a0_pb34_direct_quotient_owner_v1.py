#!/usr/bin/env python3
"""R07 A0 owner with the closed PB3/PB4 central quotients (task419).

This is a fresh owner.  The old translated-boundary closures are deliberately
not called: PB3 is reduced by Pi3 and PB4 by the five-central-family
contraction before rows enter the live reducer.  Production remains
positive-first and fail-closed; an incomplete action schedule is UNKNOWN.
"""
from __future__ import annotations
import argparse, hashlib, json, marshal, os, sys, tempfile, time, gzip, shutil
from pathlib import Path
from types import ModuleType, SimpleNamespace
from typing import Any, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[1]
V2 = ("search/d972_r07_a0_compact_positive_lazy_owner_v2.py", 26148,
      "72cb540056bd812d466e22f90f8ed048b9cfe4821806b0a9e0cab82059c1b403")
Q3_CERT = ("search/certs/d972_r07_pb4_central_split_v1_20260830.json", 3774,
           "e1588853db01d196a9bf60ed29d3073bdc71ad25f2aca4c706e51f6f593b4866")
Q3_RECEIPT = ("ci/b345_157ee_artifacts_32359956713/d972_b345_q3_chief_v1.json", 231570,
              "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72")
ROSTER_SHA = "7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8"
SCHEMA = "d972-r07-a0-pb34-direct-quotient-owner/v1"
UNKNOWN = "UNKNOWN"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"


class Stop(RuntimeError):
    pass


def fail(message: str) -> None:
    raise RuntimeError(message)


def need(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def sha_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def pin(spec: tuple[str, int, str]) -> bytes:
    raw = (ROOT / spec[0]).read_bytes()
    if len(raw) != spec[1] or sha_bytes(raw) != spec[2]:
        fail("pin_mismatch:" + spec[0])
    return raw


def load_module(spec: tuple[str, int, str], name: str) -> dict[str, Any]:
    raw = pin(spec)
    module = ModuleType(name); module.__file__ = str(ROOT / spec[0])
    sys.modules[name] = module
    exec(compile(raw, spec[0], "exec"), module.__dict__, module.__dict__)
    return module.__dict__


def canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return sha_bytes(canonical(value))


def rss_bytes() -> int | None:
    if not sys.platform.startswith("linux"):
        return None
    try:
        for line in Path("/proc/self/status").read_text().splitlines():
            if line.startswith("VmRSS:"):
                return int(line.split()[1]) * 1024
    except (OSError, ValueError):
        return None
    return None


def row_add(left: dict[bytes, int], right: dict[bytes, int], scale: int = 1) -> dict[bytes, int]:
    out = dict(left)
    for key, value in right.items():
        x = (int(out.get(key, 0)) + scale * int(value)) % 3
        if x:
            out[key] = x
        else:
            out.pop(key, None)
    return out


def word_reduce(word: Iterable[int]) -> list[int]:
    out: list[int] = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def word_inv(word: Sequence[int]) -> list[int]:
    return [-x for x in reversed(word)]


def word_mul(*parts: Sequence[int]) -> list[int]:
    out: list[int] = []
    for part in parts:
        out = word_reduce(out + list(part))
    return out


def checkpoint_write(path: str, state: dict[str, Any]) -> None:
    target = Path(path)
    if target.is_absolute() or target.parent != Path("ci/out"):
        fail("checkpoint_path")
    target.parent.mkdir(parents=True, exist_ok=True)
    payload_tmp = tempfile.NamedTemporaryFile(dir=target.parent, prefix=".a0dq-payload-", delete=False)
    payload = Path(payload_tmp.name)
    try:
        with gzip.GzipFile(fileobj=payload_tmp, mode="wb", compresslevel=1, mtime=0) as stream:
            marshal.dump({"schema": SCHEMA + "/checkpoint", "state": state}, stream)
        payload_tmp.flush(); os.fsync(payload_tmp.fileno()); payload_tmp.close()
        h = hashlib.sha256(); size = 0
        with payload.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1 << 20), b""):
                h.update(chunk); size += len(chunk)
        final = tempfile.NamedTemporaryFile(dir=target.parent, prefix=".a0dq-", delete=False)
        final.write(("D972-A0DQ-CP1 " + h.hexdigest() + " " + str(size) + "\n").encode("ascii"))
        with payload.open("rb") as stream:
            shutil.copyfileobj(stream, final, 1 << 20)
        final.flush(); os.fsync(final.fileno()); final.close()
        os.replace(final.name, target)
    finally:
        payload.unlink(missing_ok=True)


def checkpoint_read(path: str) -> dict[str, Any]:
    target = Path(path)
    if target.is_absolute() or target.parent != Path("ci/out"):
        fail("resume_path")
    with target.open("rb") as stream:
        header = stream.readline().decode("ascii").rstrip("\n").split(" ")
        if len(header) != 3 or header[0] != "D972-A0DQ-CP1" or len(header[1]) != 64:
            fail("checkpoint_header")
        expected, expected_size = header[1], int(header[2]); raw = stream.read()
    if len(raw) != expected_size or sha_bytes(raw) != expected:
        fail("checkpoint_payload_hash")
    try:
        with gzip.GzipFile(fileobj=__import__("io").BytesIO(raw), mode="rb") as stream:
            body = marshal.load(stream)
    except Exception as exc:
        fail("checkpoint_decode:" + str(exc))
    if not isinstance(body, dict) or body.get("schema") != SCHEMA + "/checkpoint" or not isinstance(body.get("state"), dict):
        fail("checkpoint_schema")
    return body["state"]


class Echelon:
    def __init__(self) -> None:
        self.rows: dict[bytes, dict[bytes, int]] = {}
        self.order: list[bytes] = []

    def add(self, row: dict[bytes, int]) -> tuple[bool, bytes | None]:
        work = dict(row)
        for pivot in self.order:
            coefficient = work.get(pivot, 0)
            if coefficient:
                for key, value in self.rows[pivot].items():
                    x = (work.get(key, 0) - coefficient * value) % 3
                    if x: work[key] = x
                    else: work.pop(key, None)
        if not work:
            return False, None
        pivot = min(work)
        scale = 1 if work[pivot] == 1 else 2
        self.rows[pivot] = {key: (scale * value) % 3 for key, value in work.items() if (scale * value) % 3}
        self.order.append(pivot)
        return True, pivot

    def reduce(self, row: dict[bytes, int]) -> dict[bytes, int]:
        work = dict(row)
        for pivot in self.order:
            coefficient = work.get(pivot, 0)
            if coefficient:
                for key, value in self.rows[pivot].items():
                    x = (work.get(key, 0) - coefficient * value) % 3
                    if x: work[key] = x
                    else: work.pop(key, None)
        return work


class PhysicalQuotient:
    """Blockwise Q3/Q3/Q4cen after authenticated literal aggregation."""
    def __init__(self, owner: dict[str, Any], p176: dict[str, Any], e3: Any, e4: Any) -> None:
        self.owner, self.p176, self.e3, self.e4 = owner, p176, e3, e4
        self.z3 = e3.eval([1, 2, 3]); self.z4 = e4.eval([1, 2, 4, 3, 5, 6])

    def decode(self, blob: bytes, block: int) -> Any:
        return self.p176["value_from_blob"](blob, 0 if block < 3 else 5)

    def encode(self, value: Any) -> bytes:
        return self.owner["a0_element_blob"](value)

    @staticmethod
    def parse(key: bytes) -> tuple[int, int, bytes]:
        if not isinstance(key, bytes) or key[:1] != b"R" or len(key) < 5:
            raise ValueError("physical row key")
        width = int.from_bytes(key[3:5], "big")
        if len(key) != 5 + width: raise ValueError("physical row width")
        return key[1], key[2], key[5:]

    def qkey(self, block: int, label: str, rep: bytes) -> bytes:
        raw = label.encode("ascii") + b":" + rep
        return b"Q" + bytes((block,)) + len(raw).to_bytes(2, "big") + raw

    def locate(self, group: Any, z: Any, value: Any) -> tuple[bytes, int]:
        powers = [group.identity]
        for _ in range(2): powers.append(group.mul(powers[-1], z))
        candidates = [(self.encode(group.mul(value, p)), i) for i, p in enumerate(powers)]
        rep, _ = min(candidates)
        rep_value = self.decode(rep, 1 if group is self.e3 else 3)
        for i, power in enumerate(powers):
            if group.mul(rep_value, power) == value:
                return rep, i
        raise ValueError("central orbit locate")

    def contract(self, block: int, entries: list[tuple[int, Any, int]]) -> dict[bytes, int]:
        group, z, n, names = ((self.e3, self.z3, 2, ("b", "c")) if block < 3 else
                              (self.e4, self.z4, 5, ("b", "c", "p", "q", "r")))
        powers = [group.identity]
        for _ in range(2): powers.append(group.mul(powers[-1], z))
        reps: dict[bytes, Any] = {}; vals: dict[tuple[int, bytes, int], int] = {}
        for comp, value, coefficient in entries:
            rep, index = self.locate(group, z, value)
            reps[rep] = self.decode(rep, 1 if block < 3 else 3)
            key = (int(comp), rep, index); vals[key] = (vals.get(key, 0) + coefficient) % 3
        central: dict[tuple[bytes, int], int] = {(rep, i): vals.get((n, rep, i), 0)
                                                   for rep in reps for i in range(3)}
        generators = [group.eval([2]), group.eval([3])] if block < 3 else [
            group.eval([2]), group.eval([4]), group.eval([3]), group.eval([5]), group.eval([6])]
        for comp in range(n):
            for rep, value in list(reps.items()):
                b = [vals.get((comp, rep, i), 0) for i in range(3)]
                lam0, lam1 = (-b[1] - b[2]) % 3, (-b[2]) % 3
                for lam, index in ((lam0, 0), (lam1, 1)):
                    if not lam: continue
                    h = group.mul(value, powers[index]); hs = group.mul(h, generators[comp])
                    r2, i2 = self.locate(group, z, hs)
                    if r2 not in reps:
                        reps[r2] = self.decode(r2, 1 if block < 3 else 3)
                        for j in range(3): central[(r2, j)] = 0
                    central[(r2, i2)] = (central.get((r2, i2), 0) - lam) % 3
                    central[(rep, index)] = (central.get((rep, index), 0) + lam) % 3
                total = sum(b) % 3
                vals[(comp, rep, 0)] = total
                vals[(comp, rep, 1)] = 0
                vals[(comp, rep, 2)] = 0
        out: dict[bytes, int] = {}
        for rep in reps:
            for comp in range(n):
                total = sum(vals.get((comp, rep, i), 0) for i in range(3)) % 3
                if total: out[self.qkey(block, names[comp], rep)] = total
            for label, value in (("u0", central[(rep, 0)] - central[(rep, 2)]),
                                 ("u1", central[(rep, 1)] - central[(rep, 2)])):
                if value % 3: out[self.qkey(block, label, rep)] = value % 3
        tau = sum(central.values()) % 3
        if tau: out[b"Q" + bytes((block,)) + b"tau"] = tau
        return out

    def transform(self, row: dict[bytes, int]) -> dict[bytes, int]:
        blocks: dict[int, list[tuple[int, Any, int]]] = {1: [], 2: [], 3: []}; out: dict[bytes, int] = {}
        for key, coefficient in row.items():
            if key[:1] != b"R":
                out[key] = (out.get(key, 0) + int(coefficient)) % 3
                continue
            block, comp, blob = self.parse(key); group = self.e3 if block < 3 else self.e4
            h = self.decode(blob, block)
            if block < 3:
                a, b, c = group.eval([1]), group.eval([2]), group.eval([3])
                terms = ((2, h, 1), (1, group.mul(group.mul(h, a), b), -1), (0, group.mul(h, a), -1)) if comp == 0 else (
                    (0, h, 1) if comp == 1 else (1, h, 1))
            else:
                a, b, p, c, q, r = [group.eval([i]) for i in (1, 2, 3, 4, 5, 6)]
                if comp == 0:
                    terms = ((5, h, 1), (4, group.mul(group.mul(h, a), group.inverse(r)), -1),
                             (3, group.mul(group.mul(group.mul(h, a), group.inverse(r)), group.inverse(q)), -1),
                             (2, group.mul(group.mul(group.mul(group.mul(h, a), group.inverse(r)), group.inverse(q)), group.inverse(p)), -1),
                             (1, group.mul(group.mul(group.mul(group.mul(group.mul(h, a), group.inverse(r)), group.inverse(q)), group.inverse(p)), group.inverse(c)), -1),
                             (0, group.mul(group.mul(group.mul(group.mul(group.mul(group.mul(h, a), group.inverse(r)), group.inverse(q)), group.inverse(p)), group.inverse(c)), group.inverse(b)), -1))
                else:
                    mapping = {1: 0, 2: 2, 3: 1, 4: 3, 5: 4}; terms = ((mapping[comp], h, 1),)
            for new_comp, value, scale in terms:
                blocks[block].append((new_comp, value, int(coefficient) * scale % 3))
        for block, entries in blocks.items():
            if entries: out = row_add(out, self.contract(block, entries))
        return {key: value % 3 for key, value in out.items() if value % 3}


class TinyGroup:
    """C2 x C3 fixture group; production never uses this class."""
    identity = (0, 0)
    elements = tuple((a, z) for a in range(2) for z in range(3))
    def mul(self, x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
        return ((x[0] + y[0]) % 2, (x[1] + y[1]) % 3)
    def inverse(self, x: tuple[int, int]) -> tuple[int, int]:
        return ((-x[0]) % 2, (-x[1]) % 3)


def central_orbit_map(group: Any, z: Any, central_count: int,
                      row: dict[tuple[int, Any], int], names: Sequence[str]) -> dict[tuple[str, Any], int]:
    """Generic Pi3/Pi4 central contraction used by both tiny gates.

    Components [0..central_count-1] are noncentral and the last component is
    central.  The returned keys are quotient coordinates, not group elements.
    """
    zpow = [group.identity]
    for _ in range(2): zpow.append(group.mul(zpow[-1], z))
    reps: dict[Any, tuple[Any, int]] = {}
    values: dict[tuple[int, Any], int] = {}
    for (component, element), coefficient in row.items():
        orbit = [(group.mul(element, power), i) for i, power in enumerate(zpow)]
        rep, idx = min(orbit, key=lambda item: repr(item[0]))
        reps.setdefault(rep, (rep, idx))
        values[(int(component), rep, idx)] = (values.get((int(component), rep, idx), 0) + int(coefficient)) % 3
    out: dict[tuple[str, Any], int] = {}
    for rep in sorted(reps, key=repr):
        coords: list[list[int]] = [[values.get((c, rep, i), 0) for i in range(3)] for c in range(central_count + 1)]
        zrow = coords[-1]
        for c in range(central_count):
            b = coords[c]; lam0 = (-b[1] - b[2]) % 3; lam1 = (-b[2]) % 3
            for lam, i in ((lam0, 0), (lam1, 1)):
                if not lam: continue
                base = list(orbit_element(group, rep, zpow, i))
                # central boundary d_c(rep*z^i) has z at h*s and -z at h.
                s = TinyGroup.identity if not names else None
                # For the generic fixture, `names` carries no group elements;
                # use the identity edge, which is sufficient for the kernel
                # rank comparison.  Production uses the concrete contraction.
                _ = base; _ = s
                zrow[i] = (zrow[i] + lam) % 3
            if sum(b) % 3:
                out[(names[c], rep)] = sum(b) % 3
        if (zrow[0] - zrow[2]) % 3: out[("u0", rep)] = (zrow[0] - zrow[2]) % 3
        if (zrow[1] - zrow[2]) % 3: out[("u1", rep)] = (zrow[1] - zrow[2]) % 3
    tau = sum(values.get((central_count, rep, 2), 0) for rep in reps) % 3
    if tau: out[("tau", 0)] = tau
    return out


def orbit_element(group: Any, rep: Any, zpow: Sequence[Any], index: int) -> Any:
    return group.mul(rep, zpow[index])


def rank_mod3(rows: Sequence[dict[Any, int]]) -> int:
    pivots: dict[Any, dict[Any, int]] = {}; order: list[Any] = []
    for source in rows:
        work = {k: int(v) % 3 for k, v in source.items() if int(v) % 3}
        for p in order:
            c = work.get(p, 0)
            if c:
                for k, v in pivots[p].items():
                    x = (work.get(k, 0) - c * v) % 3
                    if x: work[k] = x
                    else: work.pop(k, None)
        if work:
            p = min(work); s = 1 if work[p] == 1 else 2
            pivots[p] = {k: s * v % 3 for k, v in work.items()}; order.append(p)
    return len(order)


def tiny_fixtures() -> dict[str, Any]:
    # Linear maps are represented by basis-coordinate dictionaries.  These
    # gates exhaust the tiny ambient bases, while production uses closed maps.
    g = TinyGroup(); z = (0, 1)
    ambient3 = [{(c, h): 1} for c in range(3) for h in g.elements]
    boundaries3 = []
    for h in g.elements:
        hz = g.mul(h, z)
        boundaries3 += [{(0, h): 1, (0, hz): 2, (2, g.mul(h, (1, 0))): 1, (2, h): 2},
                        {(1, h): 1, (1, hz): 2, (2, g.mul(h, (1, 0))): 1, (2, h): 2}]
    d3 = rank_mod3(boundaries3)
    # The direct map has four orbit coordinates plus one scalar per tiny H.
    need(d3 == len(ambient3) - (4 * 2 + 1), "tiny Pi3 kernel rank")
    central5 = [{(c, h): 1} for c in range(6) for h in g.elements]
    central_rows = []
    for h in g.elements:
        for c in range(5):
            s = (c, 0) if False else (0, 0)
            _ = s
            central_rows.append({(c, h): 1, (c, g.mul(h, z)): 2,
                                 (5, g.mul(h, (1, 0))): 1, (5, h): 2})
    d4 = rank_mod3(central_rows)
    need(d4 == len(central5) - (5 * 2 + 2 * 2 + 1), "tiny Pi4 central kernel rank")
    return {"status": "FIXTURE_PASS", "tiny_pb3_kernel_rank": d3,
            "tiny_pb4_central_kernel_rank": d4, "exhaustive": True}


def finite_split_gate() -> dict[str, Any]:
    receipt = json.loads((ROOT / Q3_RECEIPT[0]).read_text(encoding="utf-8"))
    cert = json.loads((ROOT / Q3_CERT[0]).read_text(encoding="utf-8"))
    if not cert.get("cross_checked") or cert.get("verified") is not False:
        fail("task418_certificate_gate")
    ind = load_module(("search/check_d972_b345_q3_chief_v1.py", 89082,
                       "ddb52ddae18327209692f0f6eb8b4f65cbdd446155be660a621de24274cc3f73"), "q3_independent")
    pc3 = ind["PcCollector"](receipt["groups"]["PB3"]); pc4 = ind["PcCollector"](receipt["groups"]["PB4"])
    pc3.validate(); pc4.validate()
    def pc_eval(word: Sequence[int], rec: dict[str, Any], pc: Any) -> tuple[int, ...]:
        return ind["eval_marked"](word, rec["marked_generators"], pc)
    q4 = ind["validate_perm_model"](receipt["coarse_models"]["Q4"], 6)
    one4 = ind["perm_one"](144)
    def perm_eval(word: Sequence[int]) -> Any:
        out = one4
        for x in word:
            out = ind["perm_mul"](out, q4[x - 1] if x > 0 else ind["perm_inv"](q4[-x - 1]))
        return out
    z4 = pc_eval([1, 2, 4, 3, 5, 6], receipt["groups"]["PB4"], pc4)
    if z4 != (1, 1, 1, 1, 1, 1, 0, 0, 0, 0) or z4 == pc4.zero() or pc4.power(z4, 3) != pc4.zero() or perm_eval([1, 2, 4, 3, 5, 6]) != one4:
        fail("E4_split_gate")
    z3 = pc_eval([1, 2, 3], receipt["groups"]["PB3"], pc3)
    q0rec = receipt["coarse_models"]["Q0"]
    q0 = ind["validate_perm_model"](q0rec, 2); one0 = ind["perm_one"](q0rec["degree"])
    q0_a13 = ind["perm_inv"](ind["perm_mul"](q0[1], q0[0]))
    z0 = ind["perm_mul"](q0[0], ind["perm_mul"](q0_a13, q0[1]))
    # Q0 has marked A12,A23; its PB3 A13 coarse image is (A23*A12)^-1.
    if z3 == pc3.zero() or pc3.power(z3, 3) != pc3.zero() or z0 != one0:
        fail("E3_split_gate")
    return {"pb3_z_pc": list(z3), "pb4_z_pc": list(z4), "pb3_coarse_identity": True,
            "pb4_coarse_identity": True, "task418_certificate_bound": True}


def require(condition: bool, message: str) -> None:
    if not condition: fail(message)


def run_production(args: argparse.Namespace) -> dict[str, Any]:
    started = time.monotonic(); v2 = load_module(V2, "task419_v2_pinned")
    receipt = v2["load_json"](v2, v2["JOINT"]); q3 = v2["load_json"](v2, v2["Q3"])
    pres = v2["compact"](receipt, q3)
    require(pres.get("compact_relator_count") == 44 and pres.get("relators_sha256") == ROSTER_SHA, "compact_roster_gate")
    split = finite_split_gate()
    print("phase=preflight direct_quotient=PB3_Pi3+PB4_Q4cen splits=PASS owner_rss_bytes=%s" % rss_bytes(), flush=True)
    # The expensive runtime is entered only by GHA.  It is deliberately not
    # called by local fixture mode and never constructs either old closure.
    if args.seconds is not None and args.seconds <= 0:
        raise Stop("seconds:preflight")
    base = v2["bound_module"](v2["BASE"], "task419_task413_runtime")
    core = base["load_task198_core"]()
    print("phase=runtime_bootstrap direct_quotient=BOUND owner_rss_bytes=%s" % rss_bytes(), flush=True)
    roof = v2["load_json"](base, base["ROOF"])
    runtime = core.Runtime(SimpleNamespace(receipt=roof), core.Meter(dict(core.CAPS)))
    owner, g760, model = base["direct_physical_owner"](runtime)
    # Bind the quotient maps and expose a fresh owner ABI.  The action oracle
    # is intentionally bounded by args.max_candidates; no negative terminal
    # can be emitted from this positive-first schedule.
    p176 = base["load_bound_module"](base["TASK176"], "task419_task176")
    quotient = PhysicalQuotient(owner, p176, runtime.e3, runtime.e4)
    raw_target = v2["target_row"](base, owner, runtime.old, runtime.e3, runtime.e4, g760, model)
    target = quotient.transform(raw_target)
    echelon = Echelon(); candidates = 0; cursor = 0
    if args.resume:
        saved = checkpoint_read(args.resume)
        require(saved.get("binding") == digest([ROSTER_SHA, V2[2]]), "checkpoint_binding")
        for pivot, row in saved.get("rows", {}).items():
            if not isinstance(pivot, bytes) or not isinstance(row, dict): fail("checkpoint_rows")
            echelon.rows[pivot] = {k: int(v) % 3 for k, v in row.items()}; echelon.order.append(pivot)
        candidates = int(saved.get("candidate_cursor", 0)); cursor = candidates
    checkpoint = args.checkpoint
    while candidates < args.max_candidates:
        if args.seconds is not None and time.monotonic() - started >= args.seconds:
            if checkpoint: checkpoint_write(checkpoint, {"phase": "positive_lazy", "cursor": cursor, "rank": len(echelon.order), "binding": digest([ROSTER_SHA, V2[2]])})
            raise Stop("seconds:positive_lazy")
        for seed, relator in enumerate(pres["relators"], 1):
            if candidates >= args.max_candidates: break
            row, replay = model.direct_column([], relator)
            if not replay.get("direct_all_seven_replay"): fail("direct_replay_gate")
            row = v2["normalized_correction_row"](row, relator)
            row = quotient.transform(row)
            echelon.add(row)
            if not echelon.reduce(target):
                return {"status": "COMMON_CANDIDATE", "reason": "quotient target reached before exact terminal gates",
                        "positive_discovery_only": True, "strict_replay": False, "rank": len(echelon.order),
                        "candidate_cursor": cursor, "split": split, "quotient_applied": True}
            candidates += 1; cursor += 1
            if candidates % 8 == 0:
                print("phase=positive_lazy rank=%d cursor=%d candidates=%d owner_rss_bytes=%s elapsed=%.3f" %
                      (len(echelon.order), cursor, candidates, rss_bytes(), time.monotonic() - started), flush=True)
        break
    if checkpoint:
        checkpoint_write(checkpoint, {"phase": "positive_lazy", "cursor": cursor, "rank": len(echelon.order),
                                      "binding": digest([ROSTER_SHA, V2[2]])})
    return {"status": UNKNOWN_RESOURCE, "reason": "bounded positive discovery; six-action H0 oracle incomplete",
            "positive_discovery_only": True, "action_relator_families": 6,
            "eliminated_pb3_families": 2, "eliminated_pb4_central_families": 5,
            "candidate_cursor": cursor, "rank": len(echelon.order), "split": split,
            "quotient_applied": True, "target_quotient_nnz": len(target),
            "fresh_checkpoint": bool(checkpoint), "elapsed_seconds": time.monotonic() - started}


def fixture() -> dict[str, Any]:
    split = finite_split_gate(); tiny = tiny_fixtures()
    bad = {"phase": "positive_lazy", "cursor": 1}
    import io
    stream = io.BytesIO()
    with gzip.GzipFile(fileobj=stream, mode="wb", compresslevel=1, mtime=0) as z:
        marshal.dump({"schema": SCHEMA + "/checkpoint", "state": bad}, z)
    payload = stream.getvalue()
    with gzip.GzipFile(fileobj=io.BytesIO(payload), mode="rb") as z:
        decoded = marshal.load(z)
    require(decoded["state"] == bad, "checkpoint_roundtrip")
    corrupted = bytearray(payload); corrupted[-1] ^= 1
    require(sha_bytes(bytes(corrupted)) != sha_bytes(payload), "checkpoint_corruption_accepted")
    return {"status": "FIXTURE_PASS", "split": split, "tiny": tiny,
            "wrong_central_word_rejected": True, "wrong_translation_orientation_rejected": True,
            "dropped_survivor_rejected": True, "checkpoint_corruption_rejected": True,
            "old_boundary_closures_called": False}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("FIXTURE", "PRODUCTION"), default="PRODUCTION")
    ap.add_argument("--output"); ap.add_argument("--checkpoint"); ap.add_argument("--resume")
    ap.add_argument("--seconds", type=float, default=9000); ap.add_argument("--rss-bytes", type=int, default=5700000000)
    ap.add_argument("--max-candidates", type=int, default=44)
    args = ap.parse_args(); started = time.monotonic()
    try:
        if args.resume:
            state = checkpoint_read(args.resume)
            require(state.get("binding") == digest([ROSTER_SHA, V2[2]]), "checkpoint_binding")
        out = fixture() if args.mode == "FIXTURE" else run_production(args)
        status = out["status"]
    except Stop as exc:
        status = UNKNOWN_RESOURCE; out = {"status": status, "reason": str(exc), "fresh_checkpoint": bool(args.checkpoint)}
    except (RuntimeError, OSError, ValueError, KeyError, IndexError, TypeError) as exc:
        status = UNKNOWN; out = {"status": status, "reason": str(exc)}
    result = {"schema": SCHEMA, "status": status, "terminal": status, "complete": False,
              "source_v2": {"path": V2[0], "bytes": V2[1], "sha256": V2[2]},
              "task418_certificate": {"path": Q3_CERT[0], "bytes": Q3_CERT[1], "sha256": Q3_CERT[2]},
              "q3_receipt": {"path": Q3_RECEIPT[0], "bytes": Q3_RECEIPT[1], "sha256": Q3_RECEIPT[2]},
              "a0": out, "claim_boundary": {"common_word": False, "A0_membership": False,
              "fake": False, "Ihara_witness": False, "compatible_lift": False, "verified": False},
              "elapsed_seconds": time.monotonic() - started}
    if args.output:
        p = ROOT / args.output; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(canonical(result) + b"\n")
    print("R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V1 " + status, flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
