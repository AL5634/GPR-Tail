#!/usr/bin/env python3
"""
run_all.py — Master control script for the replication package.

Reproduces all results in:
  "Geopolitical Risk and the Deep Out-of-the-Money Put Puzzle:
   Tail Geometry across Global Equity Markets" (target: International Review of Finance)

Stages:
  1  download_gpr.py               Traditional & AI-GPR indices
  2  download_yfinance_complements.py   yfinance emerging-market complements
  3  download_macro_controls.py    DXY, S&P GSCI, WTI, Gold + bilateral FX
  4  merge_and_synthesize.py       Master daily panel (GPR)
  5  build_master_controls.py      Add FX/commodity columns + country controls
  6  reproduce_empirical_results.py    Tables I-VII + Figure 1 (baseline)
  7  reproduce_with_controls.py    Robustness Tables R1-R3 (FX/commodity controls)

Outputs (../data, ../results):
  - gpr_empirical_master_daily.csv            master panel (190,229 rows, 45 indices)
  - gpr_empirical_master_daily_controls.csv   master panel + FX/commodity columns
  - country_macro_controls.csv                country-level FX vol & commodity beta
  - estimated_index_results.csv               per-index baseline POT/geometry
  - controlled_model_results.csv              per-index controlled POT/geometry
  - academic_tables_report.md                 Tables I-VII
  - robustness_controls_report.md             Tables R1-R3
  - rule_of_law_vs_curvature.png              Figure 1

Usage:
  python run_all.py                 # full pipeline
  python run_all.py --skip-download # reuse cached raw data
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent / "src"

PIPELINE = [
    (1, "download_gpr.py", "Download traditional & AI-GPR indices", True),
    (2, "download_yfinance_complements.py", "Download yfinance emerging-market complements", True),
    (3, "download_macro_controls.py", "Download DXY/GSCI/WTI/Gold + bilateral FX", True),
    (4, "merge_and_synthesize.py", "Merge & synthesize master daily panel", False),
    (5, "build_master_controls.py", "Add FX/commodity columns + country controls", False),
    (6, "reproduce_empirical_results.py", "Reproduce Tables I-VII & Figure 1", False),
    (7, "reproduce_with_controls.py", "Robustness Tables R1-R3 (DXY+GSCI)", False),
    (8, "extract_vdem_governance.py", "Extract V-Dem governance measures (public data)", False),
    (9, "build_governance_redesign.py", "Build WGI+V-Dem+GDP governance cross-section", False),
    (10, "reproduce_controls_full.py", "Result 1: full FX/commodity controls", False),
    (11, "reproduce_governance_redesign.py", "Result 2: redesigned governance multi-measure", False),
    (12, "generate_mechanism_figures.py", "Figure 3: P-measure physical tail geometry", False),
]


def run_stage(stage_no, script, label):
    script_path = SRC_DIR / script
    if not script_path.exists():
        print(f"[stage {stage_no}] SKIP — script not found: {script_path}")
        return
    print(f"\n{'=' * 70}\n[stage {stage_no}] {label}\n  -> {script}\n{'=' * 70}")
    t0 = time.time()
    result = subprocess.run([sys.executable, str(script_path)], cwd=str(SRC_DIR))
    elapsed = time.time() - t0
    if result.returncode != 0:
        print(f"[stage {stage_no}] FAILED (exit {result.returncode}) after {elapsed:.1f}s")
        sys.exit(result.returncode)
    print(f"[stage {stage_no}] OK in {elapsed:.1f}s")


def main():
    parser = argparse.ArgumentParser(description="Master replication runner.")
    parser.add_argument("--skip-download", action="store_true",
                        help="Skip download stages (1-3) and reuse cached raw data.")
    args = parser.parse_args()

    print("Replication pipeline — GPR & the Deep OTM Put Puzzle")
    print(f"Source directory: {SRC_DIR}")

    selected = PIPELINE
    if args.skip_download:
        selected = [s for s in PIPELINE if not s[3]]
        print("Note: --skip-download set; reusing cached raw data (stages 1-3 skipped).")

    t_start = time.time()
    for stage_no, script, label, _is_dl in selected:
        run_stage(stage_no, script, label)

    print(f"\n{'=' * 70}")
    print(f"PIPELINE COMPLETE in {time.time() - t_start:.1f}s")
    print("Inspect ../results/academic_tables_report.md for Tables I-VII,")
    print("../results/robustness_controls_report.md for Tables R1-R3, and")
    print("../results/rule_of_law_vs_curvature.png for Figure 1.")
    print(f"{'=' * 70}")


if __name__ == "__main__":
    main()
