#!/usr/bin/env python3
"""
build_master_controls.py — Merge macro controls into the master panel and build
country-level cross-sectional controls.

Outputs:
  data/gpr_empirical_master_daily_controls.csv  (master panel + DXY/GSCI/WTI/GOLD returns)
  data/country_macro_controls.csv               (country-level FX volatility & commodity beta)
"""
import os

import numpy as np
import pandas as pd

START = "2005-01-01"
END = "2024-12-31"

GLOBAL_SERIES = ["DXY", "GSCI", "WTI", "GOLD"]

CURRENCY_TICKERS = {
    "ARG": "ARS", "AUS": "AUD", "AUT": "EUR", "BEL": "EUR", "BRA": "BRL",
    "CAN": "CAD", "CHL": "CLP", "CHN": "CNY", "FRA": "EUR", "DEU": "EUR",
    "GRC": "EUR", "HKG": "HKD", "HUN": "HUF", "IND": "INR", "IDN": "IDR",
    "IRL": "EUR", "ITA": "EUR", "JPN": "JPY", "MYS": "MYR", "MEX": "MXN",
    "NLD": "EUR", "NZL": "NZD", "PAK": "PKR", "RUS": "RUB", "SAU": "SAR",
    "SGP": "SGD", "ZAF": "ZAR", "KOR": "KRW", "CHE": "CHF", "TWN": "TWD",
    "TUR": "TRY", "GBR": "GBP",
}


def load_series(data_dir, name):
    path = os.path.join(data_dir, f"yf_{name}.csv")
    if not os.path.exists(path):
        return None
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df[["Date", "Ret"]].rename(columns={"Ret": f"{name}_ret"})
    return df.drop_duplicates(subset=["Date"]).sort_values("Date")


def main():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base, "data")

    master_path = os.path.join(data_dir, "gpr_empirical_master_daily.csv")
    df = pd.read_csv(master_path)
    df["Date"] = pd.to_datetime(df["Date"])

    # 1. Merge time-series macro controls (aligned by Date)
    for name in GLOBAL_SERIES:
        s = load_series(data_dir, name)
        if s is None:
            print(f"[warn] {name} series missing; column set to NaN")
            df[f"{name}_ret"] = np.nan
            continue
        df = df.merge(s, on="Date", how="left")
        print(f"[ok] merged {name}_ret: {s[f'{name}_ret'].notna().sum()} matched")

    # Standardize DXY, GSCI, and WTI returns (zero mean, unit variance) over the
    # de-duplicated daily series — same convention as GPRD_std — so the
    # conditioning coefficients are directly comparable and numerically stable.
    for name in ["DXY", "GSCI", "WTI"]:
        if f"{name}_ret" not in df.columns:
            continue
        dedup = df.drop_duplicates(subset=["Date"])[f"{name}_ret"].dropna()
        m, s = dedup.mean(), dedup.std()
        df[f"{name}_std"] = (df[f"{name}_ret"] - m) / s
        print(f"[ok] standardized {name}_std (mean={m:.6f}, std={s:.6f})")

    # 1b. Per-country bilateral USD FX return (standardized), merged by ISO+Date
    fx_parts = []
    for iso in df["ISO_Code"].dropna().unique().tolist():
        if iso == "USA":
            continue  # numeraire country -> no currency risk
        path = os.path.join(data_dir, f"yf_FX_{iso}.csv")
        if not os.path.exists(path):
            continue
        fx = pd.read_csv(path)
        fx["Date"] = pd.to_datetime(fx["Date"])
        fx = fx[(fx["Date"] >= START) & (fx["Date"] <= END)]
        fx = fx[["Date", "Ret"]].dropna().drop_duplicates(subset=["Date"])
        m, s = fx["Ret"].mean(), fx["Ret"].std()
        fx["FX_std"] = (fx["Ret"] - m) / s
        fx["ISO_Code"] = iso
        fx_parts.append(fx[["ISO_Code", "Date", "FX_std"]])
    if fx_parts:
        fx_all = pd.concat(fx_parts, ignore_index=True)
        df = df.merge(fx_all, on=["ISO_Code", "Date"], how="left")
        # The US is the numeraire currency: bilateral USD FX exposure is exactly
        # zero (no currency risk), not missing. Setting FX_std = 0 keeps the US
        # markets (SPX, DJI, IXIC) in the common estimation sample.
        df.loc[df["ISO_Code"] == "USA", "FX_std"] = 0.0
        print(f"[ok] merged per-country bilateral FX_std: {df['FX_std'].notna().sum()} matched")

    # 2. Country-level FX volatility (annualized realized vol of USD cross returns)
    iso_list = df["ISO_Code"].dropna().unique().tolist()
    fx_vol = {}
    for iso in iso_list:
        if iso == "USA":
            fx_vol[iso] = 0.0  # numeraire country
            continue
        cur = CURRENCY_TICKERS.get(iso)
        path = os.path.join(data_dir, f"yf_FX_{iso}.csv")
        if cur is None or not os.path.exists(path):
            fx_vol[iso] = np.nan
            continue
        fx = pd.read_csv(path)
        fx["Date"] = pd.to_datetime(fx["Date"])
        fx = fx[(fx["Date"] >= START) & (fx["Date"] <= END)]
        ret = fx["Ret"].dropna()
        # Winsorize daily FX returns at the 1st/99th percentile to neutralise
        # redenomination / data-glitch spikes (e.g., single-day 1000% moves)
        # that would otherwise dominate realized volatility.
        lo, hi = ret.quantile(0.01), ret.quantile(0.99)
        ret = ret.clip(lower=lo, upper=hi)
        if len(ret) < 100:
            fx_vol[iso] = np.nan
        else:
            fx_vol[iso] = float(ret.std() * np.sqrt(252))
    df["FX_Vol"] = df["ISO_Code"].map(fx_vol)

    # 3. Country-level commodity beta (index return ~ GSCI return, full sample)
    gsci = load_series(data_dir, "GSCI")
    gsci = gsci.set_index("Date")["GSCI_ret"]
    comm_beta = {}
    for iso in iso_list:
        sub = df[df["ISO_Code"] == iso].set_index("Date")[["Return"]].copy()
        merged = sub.join(gsci, how="inner").dropna()
        if len(merged) < 100:
            comm_beta[iso] = np.nan
            continue
        x = merged["GSCI_ret"].values            # commodity return (fraction)
        y = merged["Return"].values / 100.0       # index return -> fraction
        beta = float(np.cov(x, y)[0, 1] / np.var(x))
        comm_beta[iso] = beta
    df["Commodity_Beta"] = df["ISO_Code"].map(comm_beta)

    # 4. Save extended master panel
    out_master = os.path.join(data_dir, "gpr_empirical_master_daily_controls.csv")
    df.to_csv(out_master, index=False)
    print(f"\n[ok] extended master panel -> {out_master}")
    print(f"  rows={df.shape[0]}, cols={df.shape[1]}")

    # 5. Save country-level controls
    rows = []
    for iso in iso_list:
        sub = df[df["ISO_Code"] == iso]
        rows.append({
            "ISO_Code": iso,
            "Country": sub["Country"].iloc[0],
            "FX_Vol": fx_vol[iso],
            "Commodity_Beta": comm_beta[iso],
        })
    ctrl = pd.DataFrame(rows)
    out_ctrl = os.path.join(data_dir, "country_macro_controls.csv")
    ctrl.to_csv(out_ctrl, index=False)
    print(f"[ok] country controls -> {out_ctrl}")
    print(ctrl.to_string())


if __name__ == "__main__":
    main()
