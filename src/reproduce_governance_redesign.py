#!/usr/bin/env python3
"""
reproduce_governance_redesign.py — Result 2: redesigned, publicly-sourced
institutional-quality measures and the governance-dampening channel.

Tests, for each publicly-sourced governance measure Gov_i:
    C_i = alpha + gamma * Gov_i + e_i                    (simple)
    C_i = alpha + gamma * Gov_i + d1*FX_Vol + d2*CommodityBeta
          + d3*log(GDPpc) + e_i                          (with controls)

C_i is the curvature premium from the baseline (GPR-only) and full-control tail
models, winsorized at the 97.5th percentile. Sample = significant-activation
subset (baseline LR > 4.605).

Governance measures (all period averages 2005-2024, higher = better institutions):
  WGI_ROL_avg     World Bank WGI Rule of Law estimate
  WGI_ROL_score   WGI Rule of Law 0-100 score
  v2x_rule        V-Dem Rule of Law index (0-1)
  v2x_jucon       V-Dem judicial constraints on the executive (0-1)
  v2juhcind       V-Dem high court independence
  v2x_libdem      V-Dem liberal democracy index (0-1)

Outputs: results/governance_redesign_report.md
"""
import os
import warnings

import numpy as np
import pandas as pd
from scipy.stats import kendalltau, spearmanr

import reproduce_empirical_results as rep

warnings.filterwarnings("ignore")

GOVS = ["WGI_ROL_avg", "WGI_ROL_score", "v2x_rule", "v2x_jucon", "v2juhcind", "v2x_libdem"]
CURLAB = {
    "WGI_ROL_avg": "WGI Rule of Law (est.)",
    "WGI_ROL_score": "WGI Rule of Law (0-100)",
    "v2x_rule": "V-Dem Rule of Law",
    "v2x_jucon": "V-Dem Judicial Constraints",
    "v2juhcind": "V-Dem High Court Independence",
    "v2x_libdem": "V-Dem Liberal Democracy",
}


def one_sided_stats(x, y):
    rho, p = spearmanr(x, y)
    tau, pt = kendalltau(x, y)
    return rho, p, tau, pt


def main():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base, "data")
    results_dir = os.path.join(base, "results")
    os.makedirs(results_dir, exist_ok=True)

    res = pd.read_csv(os.path.join(data_dir, "controlled_full_results.csv"))
    gov = pd.read_csv(os.path.join(data_dir, "country_governance_redesign.csv"))
    mctrl = pd.read_csv(os.path.join(data_dir, "country_macro_controls.csv"))

    m = res.merge(gov, on="ISO_Code", how="left").merge(mctrl, on="ISO_Code", how="left")

    # significant-activation subset (baseline GPR-only model)
    sig = m[m["M1_GPR_only_LR"].fillna(0) > 4.605].copy()
    print(f"Significant-activation subset: N = {len(sig)}")

    # winsorize C at 97.5th pct
    def winsor(s):
        lo, hi = s.quantile(0.025), s.quantile(0.975)
        return s.clip(lower=lo, upper=hi)

    sig["C_M1"] = winsor(sig["M1_GPR_only_C"])
    sig["C_M7"] = winsor(sig["M7_FULL_both_C"])

    L = []
    L.append("# Result 2 Report — Redesigned Governance Measures (public data)\n")
    L.append("Governance-dampening channel across six publicly-sourced institutional "
             "measures (period averages 2005-2024). Dependent variable = curvature "
             "premium C from the baseline (GPR-only) and full-control (GPR+DXY+FX+GSCI+WTI) "
             "tail models, winsorized at the 97.5th percentile. Sample = significant-"
             "activation subset.\n")

    for cname, clab in [("C_M1", "Baseline curvature (GPR only)"),
                        ("C_M7", "Full-control curvature (GPR+FX+Commodity)")]:
        L.append(f"\n## Dependent variable: {clab}\n")
        L.append("| Governance measure | gamma | t | p (2s) | p (1s) | R2 | Spearman rho | "
                 "p(1s) | Kendall tau | p(1s) | N |")
        L.append("| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |")
        for g in GOVS:
            sub = sig.dropna(subset=[cname, g])
            if len(sub) < 10:
                continue
            y = sub[cname].values
            x = sub[g].values
            r = rep.get_ols_results(y, x)
            rho, p_rho, tau, p_tau = one_sided_stats(x, y)
            L.append(f"| {CURLAB[g]} | {r['beta'][1]:.4f} | {r['t_stats'][1]:.2f} | "
                     f"{r['p_values'][1]:.4f} | {r['p_values'][1]/2:.4f} | {r['r2']:.4f} | "
                     f"{rho:.3f} | {p_rho/2:.4f} | {tau:.3f} | {p_tau/2:.4f} | {len(sub)} |")

        L.append("\n### With FX/commodity controls only (FX_Vol + CommodityBeta)\n")
        L.append("| Governance measure | gamma | t | p (2s) | p (1s) | R2 | N |")
        L.append("| :--- | :---: | :---: | :---: | :---: | :---: | :---: |")
        for g in GOVS:
            sub = sig.dropna(subset=[cname, g, "FX_Vol", "Commodity_Beta"])
            if len(sub) < 10:
                continue
            y = sub[cname].values
            X = sub[[g, "FX_Vol", "Commodity_Beta"]].values
            r = rep.get_ols_results(y, X)
            L.append(f"| {CURLAB[g]} | {r['beta'][1]:.4f} | {r['t_stats'][1]:.2f} | "
                     f"{r['p_values'][1]:.4f} | {r['p_values'][1]/2:.4f} | {r['r2']:.4f} | {len(sub)} |")

        L.append("\n### With FX/commodity + log(GDPpc) controls\n")
        L.append("| Governance measure | gamma | t | p (2s) | p (1s) | R2 | N |")
        L.append("| :--- | :---: | :---: | :---: | :---: | :---: | :---: |")
        for g in GOVS:
            sub = sig.dropna(subset=[cname, g, "FX_Vol", "Commodity_Beta", "log_GDPpc"])
            if len(sub) < 10:
                continue
            y = sub[cname].values
            X = sub[[g, "FX_Vol", "Commodity_Beta", "log_GDPpc"]].values
            r = rep.get_ols_results(y, X)
            L.append(f"| {CURLAB[g]} | {r['beta'][1]:.4f} | {r['t_stats'][1]:.2f} | "
                     f"{r['p_values'][1]:.4f} | {r['p_values'][1]/2:.4f} | {r['r2']:.4f} | {len(sub)} |")

    rep_path = os.path.join(results_dir, "governance_redesign_report.md")
    with open(rep_path, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print(f"[ok] Result 2 report -> {rep_path}")
    print("\n=== Summary: simple regression, full-control curvature (C_M7) ===")
    for g in GOVS:
        sub = sig.dropna(subset=["C_M7", g])
        if len(sub) < 10:
            continue
        r = rep.get_ols_results(sub["C_M7"].values, sub[g].values)
        rho, p_rho, _, _ = one_sided_stats(sub[g].values, sub["C_M7"].values)
        print(f"{g:<14} gamma={r['beta'][1]:>8.4f}  p1s={r['p_values'][1]/2:>7.4f}  "
              f"rho={rho:>7.3f}  rho_p1s={p_rho/2:>7.4f}  N={len(sub)}")


if __name__ == "__main__":
    main()