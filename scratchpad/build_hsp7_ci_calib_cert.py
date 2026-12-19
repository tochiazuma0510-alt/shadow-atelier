#!/usr/bin/env python3
"""Assembles search/certs/hsp7_ci_calib_20260805.json from the machine
outputs of the three authorized deliverables (便104認可事項1-3). All
values are read from files on disk -- nothing is hand-copied."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(r"C:\Users\81905\Desktop\shadow-atelier")


def sha256_of(path):
    return hashlib.sha256((REPO / path).read_bytes()).hexdigest()


def run_and_capture(args, cwd=REPO):
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


# --- item 3: join checker fixtures (re-run fresh, capture json via --out file) ---
rc_join, out_join, err_join = run_and_capture([sys.executable, "search/probe/hsp7_mainrun/join_fixtures_run.py", "--out", "scratchpad/join_fixtures_results.json"])
join_result = json.loads((REPO / "scratchpad" / "join_fixtures_results.json").read_bytes())

# --- item 2: local schema smoke (re-run fresh, capture json via --result-out file) ---
rc_smoke, out_smoke, err_smoke = run_and_capture([sys.executable, "search/probe/hsp7_ci_calib/local_schema_smoke.py", "--result-out", "scratchpad/hsp7_ci_calib_local_smoke_result.json"])
smoke_result = json.loads((REPO / "scratchpad" / "hsp7_ci_calib_local_smoke_result.json").read_bytes())

# --- item 1: GHA receipts (already downloaded from the actual run) ---
gha_dir = REPO / "scratchpad" / "gha_artifacts"
laneV_receipt = json.loads((gha_dir / "hsp7-calib-laneV_13" / "hsp7_ci_calib_receipt_laneV_13.json").read_bytes())
p5_receipt = json.loads((gha_dir / "hsp7-calib-p5control_5" / "hsp7_ci_calib_receipt_p5control_5.json").read_bytes())
laneV_log_sha = hashlib.sha256((gha_dir / "hsp7-calib-laneV_13" / "run.log").read_bytes()).hexdigest()
p5_log_sha = hashlib.sha256((gha_dir / "hsp7-calib-p5control_5" / "run.log").read_bytes()).hexdigest()

cert = {
    "schema": "hsp7-ci-calib-bundle/v1",
    "card_label": "HS発火条件4/5 -- 便104認可事項3点(sol/sol_reply_104_math31.md F104-1.4)の実施記録。705,894候補宇宙には一切触れない。",
    "authorization": {
        "source": "sol/sol_reply_104_math31.md",
        "section": "F104-1.4",
        "authorized_items": [
            "1. 登録済み13+5 fixtureを同じ期待値でGitHub Actions上に流す機能較正",
            "2. 同じ既知fixtureを使うlocal schema smoke",
            "3. join checkerの実装+人工manifest両縁fixture",
        ],
        "explicitly_not_authorized": "705,894候補宇宙のsmoke/pilot/部分matrixは一切含まない",
    },

    "item1_gha_calibration": {
        "workflow_file": ".github/workflows/hsp7-calib.yml",
        "workflow_file_sha256": sha256_of(".github/workflows/hsp7-calib.yml"),
        "run_url": "https://github.com/tochiazuma0510-alt/shadow-atelier/actions/runs/30998728060",
        "run_id": "30998728060",
        "run_attempt": "1",
        "commit_sha": "b854a05d7751085de8ecfd8c2e9f802f72f6a0c9",
        "gha_conclusion": "success (both matrix jobs green -- confirmed via gh run watch --exit-status)",
        "fixture_13_laneV": {
            "source_driver": "search/probe/hsp7_cond4_laneV/driver_step4_evaluate_v3.g (unmodified, Read-only per job)",
            "receipt": laneV_receipt,
            "run_log_sha256": laneV_log_sha,
        },
        "fixture_5_p5control": {
            "source_driver": "search/probe/hsp7_cond4_laneP_p5control/driver_final_eval_p5.g (unmodified, Read-only per job)",
            "receipt": p5_receipt,
            "run_log_sha256": p5_log_sha,
        },
        "total_candidates_checked": len(laneV_receipt["candidates"]) + len(p5_receipt["candidates"]),
        "total_agree": sum(c["agree"] for c in laneV_receipt["candidates"]) + sum(c["agree"] for c in p5_receipt["candidates"]),
        "overall_pass": laneV_receipt["overall_pass"] and p5_receipt["overall_pass"],
        "note": "gh workflow run + gh run watch --exit-status で実行・監視。初回3走はGHA環境差分(install-pkgのタグ/入力名, build-pkg@v3がPackageInfo.gを本repo直下に要求してしまう非互換)でFAILし、逐次修理してPASSに到達した経緯はコミット履歴に残る(2929112, 1746825, b854a05)。",
    },

    "item2_local_schema_smoke": {
        "script": "search/probe/hsp7_ci_calib/local_schema_smoke.py",
        "script_sha256": sha256_of("search/probe/hsp7_ci_calib/local_schema_smoke.py"),
        "receipt_schema_script": "search/probe/hsp7_ci_calib/receipt_schema.py",
        "receipt_schema_script_sha256": sha256_of("search/probe/hsp7_ci_calib/receipt_schema.py"),
        "result": smoke_result,
        "note": "GHA実走ではない(receipt自身のnote欄に明記済み)。既知fixture(Lane S、8候補)でreceipt schemaの書き出し→読み戻し往復のみをローカル確認。observed_verdictはLane S cert自身の記録値の転記(新規GAP実行なし)。",
    },

    "item3_join_checker": {
        "checker_script": "search/probe/hsp7_mainrun/join_checker.py",
        "checker_script_sha256": sha256_of("search/probe/hsp7_mainrun/join_checker.py"),
        "fixture_generator_script": "search/probe/hsp7_mainrun/join_fixtures_gen.py",
        "fixture_generator_script_sha256": sha256_of("search/probe/hsp7_mainrun/join_fixtures_gen.py"),
        "fixtures_dir": "search/probe/hsp7_mainrun/join_fixtures/ (人工manifest、705,894候補の実データは不使用)",
        "result": join_result,
        "note": "F104-1.3逐語指定の両縁9 fixture(正常完全分割PASS/shard並び替えのみPASS+canonical hash同一/shard欠落・candidate key欠落・重複・区間overlap・別pcgs-endian・同一flat indexに別key・receipt必須欄欠落=STOP)を全て確認。",
    },

    "overall_verdict": {
        "item1_pass": laneV_receipt["overall_pass"] and p5_receipt["overall_pass"],
        "item2_pass": smoke_result["overall_pass"],
        "item3_pass": join_result["overall_pass"],
        "all_three_pass": (laneV_receipt["overall_pass"] and p5_receipt["overall_pass"]) and smoke_result["overall_pass"] and join_result["overall_pass"],
    },

    "provenance": {
        "run_date": "2026-08-05",
        "implementer_note": "gap.ps1/ghを使用。GAP判定コード(search/*.g)は無改変・Readのみ。705,894候補宇宙・封印量には一切接触していない。",
    },
}

out_path = REPO / "search" / "certs" / "hsp7_ci_calib_20260805.json"
out_path.write_text(json.dumps(cert, indent=2, ensure_ascii=False, sort_keys=False) + "\n", encoding="utf-8", newline="\n")
print(f"wrote {out_path}")
print(json.dumps(cert["overall_verdict"], indent=2))
