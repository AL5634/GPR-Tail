# Robustness Report: Exchange-Rate and Commodity Controls
# Geopolitical Risk and the Deep OTM Put Puzzle (International Review of Finance)

This report re-estimates the conditional POT-GPD model with the **US Dollar Index**
(DXY) and the **S&P GSCI Commodity Index** as additional daily conditioning
covariates (lagged one day), and re-tests the paper's three hypotheses. All
verdicts are generated data-driven from the realized p-values.

---
## Table R1. GPR Activation Survives FX & Commodity Controls (H1)

The controlled model is
sigma(g,d,c) = exp(b0 + b1*g + b2*d + b3*c),  xi(g,d,c) = x0 + x1*g + x2*d + x3*c.
The LR test of H0: b1 = x1 = 0 (chi2(2), 10% crit = 4.605) asks whether GPR still
conditions the tail once FX and commodity shocks are held constant.

- Markets estimated: **43**
- GPR still significant (LR > 4.605): **26** (60%)
- Sign reversal of b1 preserved: 80% of developed markets show b1 < 0
  (tail compression) and 26% of emerging markets show b1 > 0 (tail widening).

**H1 is ROBUST to FX & commodity controls: GPR activation persists for the majority of markets.**

---
## Table R2. Governance Dampening (H3) with Cross-Sectional Controls

C_i = alpha + gamma * RuleOfLaw_i + delta1 * FX_Vol_i + delta2 * Commodity_Beta_i + e_i

| Specification | gamma (Rule of Law) | t | p (two-sided) | p (one-sided) | R2 | N |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Baseline curvature (GPR only) | -0.0178 | -1.95 | 0.0617 | 0.0309 | 0.1191 | 30 |
| Baseline + FX/Commodity controls | -0.0132 | -1.26 | 0.2176 | 0.1088 | 0.1592 | 30 |
| Controlled-model curvature | -0.0239 | -1.88 | 0.0704 | 0.0352 | 0.1122 | 30 |
| Controlled-model + FX/Commodity controls | -0.0254 | -1.72 | 0.0965 | 0.0482 | 0.1220 | 30 |

Non-parametric cross-validation on the controlled-model curvature:
- Spearman rho = -0.263 (one-sided p = 0.0802)
- Kendall tau = -0.178 (one-sided p = 0.0845)

**H3 survives directionally but with attenuated significance under controls.**

---
## Table R3. Controlled-Model Parameter Estimates (b1 and x1)

| Index | Country | b1 (GPR) | s.e. | x1 (GPR) | s.e. | b2 (DXY) | b3 (GSCI) | LR |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AEX | Netherlands | -0.1573 | 0.1027 | 0.0409 | 0.0517 | -0.0238 | -0.1490 | 5.16 |
| AS30 | Australia | -0.0233 | 0.1328 | -0.1431 | 0.0808 | 0.0492 | -0.2257 | 10.25 |
| ATX | Austria | -0.0271 | 0.1079 | -0.1570 | 0.0606 | -0.0390 | -0.0743 | 7.35 |
| AXJO | Australia | -0.0690 | 0.0901 | -0.0111 | 0.0564 | -0.0410 | -0.1712 | 2.67 |
| BEL20 | Belgium | -0.2305 | 0.1085 | 0.0412 | 0.0554 | 0.1961 | -0.0320 | 5.98 |
| BSESN | India | -0.2790 | 0.0692 | 0.0576 | 0.0550 | 0.0211 | -0.0091 | 16.64 |
| BVSP | Brazil | -0.0546 | 0.0462 | -0.1907 | 0.0514 | 0.1172 | -0.0456 | 24.08 |
| CHXN9000 | China | -0.1420 | 0.0739 | 0.0710 | 0.0630 | 0.0584 | -0.1160 | 4.48 |
| DJI | USA | 0.0084 | 0.0318 | -0.1328 | 0.0014 | -0.0471 | -0.0018 | 10.72 |
| FCHI | France | -0.3075 | 0.0963 | 0.1259 | 0.0558 | 0.0472 | -0.0829 | 9.99 |
| FTFTSEMIBN | Italy | -0.0591 | 0.1166 | 0.0590 | 0.0579 | 0.0981 | -0.0331 | 0.74 |
| FTSE | United Kingdom | 0.0012 | 0.0591 | -0.0261 | 0.0549 | 0.0449 | 0.0834 | 1.60 |
| FTWICHLL | Chile | 0.1006 | 0.0219 | -0.1850 | 0.0436 | -0.0152 | 0.0002 | 15.90 |
| FTWIMEXL | Mexico | -0.1920 | 0.0857 | -0.0011 | 0.0528 | 0.0598 | 0.0076 | 13.84 |
| GDAXI | Germany | -0.3234 | 0.0783 | 0.1477 | 0.0526 | -0.0388 | -0.1157 | 18.89 |
| GSPTSE | Canada | -0.1996 | 0.0697 | -0.0672 | 0.0552 | -0.0896 | 0.0263 | 20.15 |
| HSI | Hong Kong | 0.0203 | 0.0003 | -0.2437 | 0.0018 | -0.1128 | -0.3188 | 18.40 |
| I1ZAF001 | South Africa | -0.0139 | 0.0772 | -0.0162 | 0.0678 | 0.0276 | 0.0286 | 0.83 |
| I2PAK002 | Pakistan | 0.0833 | 0.0907 | -0.0623 | 0.0603 | -0.2044 | -0.1124 | 1.62 |
| I2SAU001 | Saudi Arabia | -0.1438 | 0.0838 | -0.0186 | 0.0911 | 0.2152 | -0.1718 | 5.88 |
| I3GRC020 | Greece | -0.0410 | 0.0788 | 0.0085 | 0.0490 | -0.0882 | -0.2854 | 0.54 |
| I3HUN001 | Hungary | -0.2147 | 0.1129 | -0.0529 | 0.0635 | -0.0513 | -0.0835 | 8.64 |
| I3RUS001 | Russia | 0.1708 | 0.0871 | 0.1389 | 0.0811 | 0.1039 | -0.2102 | 16.35 |
| I3TUR001 | Turkey | -0.0701 | 0.0794 | 0.0215 | 0.0537 | -0.0527 | -0.0660 | 0.79 |
| I4ARG001 | Argentina | -0.0707 | 0.0686 | 0.0441 | 0.0496 | 0.1409 | -0.1044 | 1.16 |
| IBOV | Brazil | 0.1013 | 0.1796 | -0.2137 | 0.0764 | 0.2561 | -0.0486 | 13.54 |
| IMOEX | Russia | -0.0909 | 0.0784 | 0.0354 | 0.0692 | -0.0315 | -0.2303 | 1.37 |
| IRTS | Russia | -0.0545 | 0.0830 | 0.0573 | 0.0595 | 0.0131 | -0.1611 | 3.96 |
| ISEQ | Ireland | 0.2342 | 0.0271 | -0.1375 | 0.0618 | -0.0500 | -0.0618 | 8.26 |
| IXIC | USA | -0.0932 | 0.0556 | -0.0176 | 0.0499 | -0.0695 | -0.0339 | 7.33 |
| JKSE | Indonesia | -0.1208 | 0.0690 | -0.0829 | 0.0602 | -0.0122 | -0.1641 | 10.38 |
| KLCI | Malaysia | -0.2231 | 0.1433 | 0.0886 | 0.0777 | -0.0407 | -0.2061 | 2.93 |
| KLSE | Malaysia | -0.1236 | 0.1057 | 0.0869 | 0.0620 | -0.1038 | -0.2777 | 1.69 |
| KS11 | South Korea | 0.0341 | 0.0530 | -0.0884 | 0.0584 | 0.2158 | -0.1914 | 6.83 |
| MERVAL | Argentina | -0.1641 | 0.0685 | 0.0188 | 0.0019 | 0.0979 | -0.1396 | 4.17 |
| MEXBOL | Mexico | -0.2245 | 0.1316 | 0.0482 | 0.0650 | 0.1607 | -0.0583 | 4.39 |
| N225 | Japan | -0.0609 | 0.0403 | -0.0202 | 0.0021 | 0.0026 | -0.0839 | 3.87 |
| NIFTY | India | 0.3188 | n/a | -0.5244 | 0.0677 | -0.0223 | -0.0712 | 14.87 |
| NZSE50FG | New Zealand | -0.2008 | 0.1145 | -0.1704 | 0.0623 | 0.0160 | -0.2236 | 16.24 |
| SPX | USA | -0.1062 | 0.0686 | -0.0399 | 0.0584 | -0.1018 | 0.0488 | 11.17 |
| SSMI | Switzerland | -0.1178 | 0.1008 | 0.0294 | 0.0516 | 0.0833 | 0.0011 | 3.78 |
| STI | Singapore | -0.3568 | 0.0737 | 0.0870 | 0.0633 | -0.0465 | -0.1450 | 26.75 |
| TWII | Taiwan | -0.1913 | 0.0519 | 0.1190 | 0.0019 | 0.1113 | -0.1673 | 5.37 |


*Notes:* Standard errors are computed from the inverse Hessian of the controlled
log-likelihood; "n/a" marks a non-positive-definite Hessian. Tail geometry is
computed with respect to GPR, holding DXY and GSCI at their unconditional mean
(zero), so the analytic Gradient/Curvature formulas remain valid.
