# Replication Package: Geopolitical Risk and the Deep OTM Put Puzzle

@Xiaoquan LIU，HKCHC;Shanghai AJ Group
## 1. Directory Structure

```
replication/
├── run_all.py                     # master runner (7 stages)
├── requirements.txt               # Python dependencies
├── README.md                      # this file
├── data/
│   ├── gpr_empirical_master_daily.csv            # master panel (GPR only, 190,229 rows)
│   ├── gpr_empirical_master_daily_controls.csv   # master panel + DXY/GSCI/WTI/GOLD + FX vol + commodity beta
│   ├── country_macro_controls.csv                # country-level FX volatility & commodity beta
│   ├── estimated_index_results.csv               # baseline per-index POT/geometry estimates
│   ├── controlled_model_results.csv              # controlled per-index POT/geometry estimates
│   ├── IDX_Gidxtrd.csv                           # CSMAR raw index returns
│   ├── data_gpr_daily_recent.dta                 # traditional daily GPR (raw)
│   ├── ai_gpr_data_daily.csv                     # AI-GPR daily (raw)
│   ├── yf_*.csv                                  # yfinance index complements
│   ├── yf_DXY.csv / yf_GSCI.csv / yf_WTI.csv / yf_GOLD.csv   # macro controls (raw)
│   └── yf_FX_<ISO>.csv                           # bilateral USD FX rates (raw)
├── src/
│   ├── download_gpr.py                           # stage 1
│   ├── download_yfinance_complements.py          # stage 2
│   ├── download_macro_controls.py                # stage 3
│   ├── merge_and_synthesize.py                   # stage 4
│   ├── build_master_controls.py                  # stage 5
│   ├── reproduce_empirical_results.py            # stage 6 (baseline)
│   ├── reproduce_with_controls.py                # stage 7 (robustness, DXY+GSCI)
│   ├── extract_vdem_governance.py                # stage 8 (V-Dem public data)
│   ├── build_governance_redesign.py              # stage 9 (WGI+V-Dem+GDP cross-section)
│   ├── reproduce_controls_full.py                # stage 10 (Result 1: full FX/commodity)
│   ├── reproduce_governance_redesign.py          # stage 11 (Result 2: governance multi-measure)
│   └── generate_mechanism_figures.py             # stage 12 (Figure 3: P-measure tail geometry)
├── 
└── results/
    ├── academic_tables_report.md                  # Tables I–VII (baseline)
    ├── robustness_controls_report.md              # Tables R1–R3 (FX/commodity robustness)
    ├── controls_full_report.md                    # Result 1: nested FX/commodity controls
    ├── governance_redesign_report.md              # Result 2: redesigned governance measures
    ├── rule_of_law_vs_curvature.png               # Figure 1
    └── fig3_physical_smirk.png                    # Figure 3 (P-measure tail geometry)
```
