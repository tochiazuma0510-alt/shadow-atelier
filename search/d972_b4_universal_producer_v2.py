#!/usr/bin/env python3
"""Runner/receipt writer for the universal B4 calculation.

The GAP source owns every group computation.  This producer only binds the
source digest, runtime output, and a versioned JSON receipt; it never assigns
arithmetic labels from a partial 324-row calculation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAP_SOURCE = ROOT / "search" / "d972_b4_universal_v2.g"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--timeout", type=int, default=1800)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="d972-b4-universal-") as temp:
        raw = Path(temp) / "gap.json"
        env = os.environ.copy()
        env["D972_B4_UNIVERSAL_OUTPUT"] = str(raw)
        command = [
            "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
            "-File", str(ROOT / "gap.ps1"), str(GAP_SOURCE),
        ]
        try:
            run = subprocess.run(
                command, cwd=ROOT, env=env, text=True,
                capture_output=True, encoding="utf-8", errors="replace",
                timeout=args.timeout,
            )
            stdout = run.stdout + run.stderr
        except subprocess.TimeoutExpired as exc:
            receipt = {
                "schema": "d972-b4-universal-producer/v2",
                "status": "UNKNOWN_TIMEOUT",
                "source_sha256": sha(GAP_SOURCE),
                "gap_stdout_tail": str(exc.stdout or "")[-4000:],
                "gap_stderr_tail": str(exc.stderr or "")[-4000:],
            }
            args.output.write_text(json.dumps(receipt, sort_keys=True) + "\n", encoding="utf-8")
            return 2
        if raw.exists():
            try:
                payload = json.loads(raw.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                payload = None
        else:
            payload = None
        if payload is None:
            # GAP Windows has no GetEnv binding in this installation, so the
            # source intentionally falls back to stdout.  Recover the final
            # JSON object without treating diagnostics as a receipt.
            for line in reversed(stdout.splitlines()):
                line = line.strip()
                if line.startswith('{"schema":"d972-b4-universal/'):
                    try:
                        payload = json.loads(line)
                    except json.JSONDecodeError:
                        payload = None
                    break
        if payload is None:
            receipt = {
                "schema": "d972-b4-universal-producer/v2",
                "status": "UNKNOWN_GAP_RUNTIME",
                "source_sha256": sha(GAP_SOURCE),
                "returncode": run.returncode,
                "gap_log_tail": stdout[-20000:],
            }
            args.output.write_text(json.dumps(receipt, sort_keys=True) + "\n", encoding="utf-8")
            print(json.dumps({"status": receipt["status"], "returncode": run.returncode}))
            return 2
        receipt = {
            "schema": "d972-b4-universal-producer/v2",
            "status": payload.get("status", "UNKNOWN"),
            "source_sha256": sha(GAP_SOURCE),
            "gap_returncode": run.returncode,
            "gap_log_tail": stdout[-20000:],
            "payload": payload,
        }
        args.output.write_text(json.dumps(receipt, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps({"status": receipt["status"], "output": str(args.output)}))
        return 0 if receipt["status"] in {"B4_PENTAGON_FAIL", "B4_PENTAGON_ALLPASS"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
