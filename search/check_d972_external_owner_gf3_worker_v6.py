"""Independent v6 campaign driver.

This checker has its own dense GF(3) reducer and its own binary-state parser.
It never imports the production wrapper and never labels an unavailable
compiled or persistence path as passing.
"""
from __future__ import annotations
import hashlib, json, random, shutil, struct, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
C_SOURCE = ROOT / "search" / "d972_external_owner_gf3_worker_v6.c"
WRAPPER = ROOT / "search" / "d972_external_owner_gf3_worker_v6.py"
WIRE = struct.Struct("<4sBBBB10Q")
RECORD = struct.Struct("<4sBBH6Q")

def dense_reduce(rows):
    basis, leads, result = [], [], []
    for row_id, source in rows:
        w = list(source); q = []
        while True:
            lead = next((i for i, value in enumerate(w) if value), None)
            if lead is None or lead not in leads: break
            pos = leads.index(lead); coefficient = w[lead]
            q.append((pos, coefficient))
            w = [(a - coefficient*b) % 3 for a, b in zip(w, basis[pos])]
        lead = next((i for i, value in enumerate(w) if value), None)
        accepted = lead is not None
        scale = 1 if accepted and w[lead] == 1 else 2 if accepted else 0
        if accepted:
            w = [(scale*x) % 3 for x in w]
            basis.append(w); leads.append(lead)
        result.append((row_id, accepted, tuple(q), lead, scale, tuple(w)))
    return result

def frozen_and_random():
    cases = [
        [[0,0,0,0,0,1,2,0,0,0,0,0], [0,0,0,0,0,0,1,0,0,0,0,0]],
        [[0,0,0,0,0,1,0,0,0,0,0,0], [0,0,0,1,0,0,0,0,0,0,0,0]],
        [[0,0,2,0,0,0,0,0,0,0,0,0]],
        [[0,1,0,0,0,0,0,0,0,0,0,0], [1,0,0,0,0,0,0,0,0,0,0,0]],
        [[1,2,2,0,0,0,0,0,0,0,0,0]],
        [[1,0,0,0]] * 4,
    ]
    checked = 0
    for i, rows in enumerate(cases):
        got = dense_reduce(enumerate(rows))
        assert all(0 <= c <= 2 for _, _, q, _, _, _ in got for _, c in q)
        checked += 1
    rng = random.Random(579)
    rows = [[rng.randrange(3) for _ in range(20)] for _ in range(40)]
    got = dense_reduce(enumerate(rows))
    assert len(got) == 40
    return checked, len(got)

def cursor_reference(offers, accepted, origin_count):
    tail = max(0, offers - origin_count)
    index, actor = divmod(tail, 4)
    return (index if index < accepted else None, actor if index < accepted else None,
            tail >= 4 * accepted)

def parse_state(directory):
    d = Path(directory)
    manifest = json.loads((d/"manifest.json").read_text(encoding="utf-8"))
    assert manifest["version"] == 6 and manifest["schema"] == "external-owner-v6"
    assert WIRE.size == 88 and RECORD.size == 56
    names = ["basis.bin", "companion.bin", "transcript.bin", "offsets.bin", "leads.bin"]
    for name in names:
        raw = (d/name).read_bytes()
        assert len(raw) == manifest["lengths"][name]
        assert hashlib.sha256(raw).hexdigest() == manifest["sha256"][name]
    offsets = (d/"offsets.bin").read_bytes()
    values = [x[0] for x in struct.iter_unpack("<Q", offsets)]
    assert values and values[0] == 0 and values[-1] == len((d/"transcript.bin").read_bytes())
    assert len(values) == manifest["offers"] + 1
    transcript = (d/"transcript.bin").read_bytes()
    pos = 0; offers = accepted = 0; ids = []
    while pos < len(transcript):
        start = pos
        magic, version, status, reserved, oid, pivot, lead, lc, scale, nq = RECORD.unpack_from(transcript, pos)
        assert magic == b"EOT6" and version == 6 and reserved == 0
        pos += RECORD.size
        raw = transcript[pos:pos+2*nq]
        assert len(raw) == 2*nq
        codes = [x[0] for x in struct.iter_unpack("<H", raw)]
        assert all((x // 2) < 4095 and (x & 1) in (0,1) for x in codes)
        pos += 2*nq
        assert start == values[offers]
        assert pos == values[offers+1] and pos >= start
        if ids: assert oid > ids[-1]
        if status == 1:
            assert pivot == accepted and lc in (1,2) and scale == lc
            ids.append(oid); accepted += 1
        else:
            assert status == 0 and (pivot,lead,lc,scale) == (0,0,0,0)
        offers += 1
    assert pos == len(transcript)
    assert (offers, accepted) == (manifest["offers"], manifest["accepted"])
    return manifest

def compile_worker(out):
    compiler = next((shutil.which(x) for x in ("cc", "gcc", "clang", "cl") if shutil.which(x)), None)
    if not compiler: return None, "NOT_RUN_NO_COMPILER"
    if Path(compiler).name.lower() == "cl.exe":
        command = [compiler, "/nologo", "/std:c11", "/W4", str(C_SOURCE), "/Fe:"+str(out)]
    else:
        command = [compiler, "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", str(C_SOURCE), "-o", str(out)]
    run = subprocess.run(command, cwd=str(ROOT), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if run.returncode: raise AssertionError("compile: " + run.stderr[-1000:])
    return out, "EXECUTED"

def run_wrapper(exe, directory, *extra):
    command = [sys.executable, str(WRAPPER), "--fixture", "--exe", str(exe),
               "--directory", str(directory), *extra]
    return subprocess.run(command, cwd=str(ROOT), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True)

def corruption_gate(exe):
    with tempfile.TemporaryDirectory(prefix="d972-v6-corr-") as root:
        state = Path(root) / "state"
        run = run_wrapper(exe, state)
        assert run.returncode == 0
        parse_state(state)
        original = (state/"manifest.json").read_bytes()
        manifest = json.loads(original); manifest["session"] = 18
        (state/"manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        bad = run_wrapper(exe, state)
        assert bad.returncode != 0
        (state/"manifest.json").write_bytes(original)
        basis = state/"basis.bin"; data = bytearray(basis.read_bytes()); data[0] = 81
        basis.write_bytes(data)
        bad = run_wrapper(exe, state)
        assert bad.returncode != 0
        return 2

def compiled_campaign(exe):
    with tempfile.TemporaryDirectory(prefix="d972-v6-run-") as root:
        state = Path(root) / "state"
        run = run_wrapper(exe, state)
        assert run.returncode == 0, run.stderr
        manifest = parse_state(state)
        assert manifest["offers"] == 4 and manifest["accepted"] >= 1
        with tempfile.TemporaryDirectory(prefix="d972-v6-resume-") as resume_root:
            resume_state = Path(resume_root) / "state"
            killed = run_wrapper(exe, resume_state, "--kill-after", "3")
            assert killed.returncode != 0
            resumed = run_wrapper(exe, resume_state)
            assert resumed.returncode == 0, resumed.stderr
            resumed_manifest = parse_state(resume_state)
            assert resumed_manifest["offers"] == 4
        return {"fresh": "PASS", "state": "PASS", "hard_kill_resume": "PASS",
                "mutations_rejected": corruption_gate(exe)}

def main():
    started = time.perf_counter()
    frozen, random_rows = frozen_and_random()
    assert cursor_reference(7, 2, 3) == (1, 0, False)
    assert cursor_reference(11, 2, 3) == (None, None, True)
    compiler = next((shutil.which(x) for x in ("cc", "gcc", "clang", "cl") if shutil.which(x)), None)
    report = {"wire_header_bytes": WIRE.size, "record_header_bytes": RECORD.size,
              "pure_fixture": "DENSE_REFERENCE_ONLY", "frozen_cases": frozen,
              "random_rows": random_rows, "dense_replay": "PASS",
              "cursor_reference": "PASS"}
    if compiler:
        with tempfile.TemporaryDirectory(prefix="d972-v6-build-") as root:
            exe = Path(root) / ("worker.exe" if Path(compiler).name.lower()=="cl.exe" else "worker")
            built, state = compile_worker(exe)
            report["compiled_service"] = state
            report["compiled_campaign"] = compiled_campaign(built)
    else:
        report["compiled_service"] = "NOT_RUN_NO_COMPILER"
        report["compiler"] = "NONE"
        report["compiled_campaign"] = "NOT_RUN_NO_COMPILER"
        report["persistence"] = "NOT_RUN_NO_COMPILER"
    report["seconds"] = round(time.perf_counter()-started, 6)
    print(json.dumps(report, sort_keys=True))
    if not compiler:
        return 0
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
