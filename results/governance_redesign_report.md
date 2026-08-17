# Result 2 Report — Redesigned Governance Measures (public data)

Governance-dampening channel across six publicly-sourced institutional measures (period averages 2005-2024). Dependent variable = curvature premium C from the baseline (GPR-only) and full-control (GPR+DXY+FX+GSCI+WTI) tail models, winsorized at the 97.5th percentile. Sample = significant-activation subset.


## Dependent variable: Baseline curvature (GPR only)

| Governance measure | gamma | t | p (2s) | p (1s) | R2 | Spearman rho | p(1s) | Kendall tau | p(1s) | N |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| WGI Rule of Law (est.) | -0.0165 | -1.58 | 0.1253 | 0.0627 | 0.0791 | -0.209 | 0.1296 | -0.141 | 0.1344 | 31 |
| WGI Rule of Law (0-100) | -0.0010 | -1.58 | 0.1253 | 0.0627 | 0.0791 | -0.209 | 0.1296 | -0.141 | 0.1344 | 31 |
| V-Dem Rule of Law | -0.0422 | -1.05 | 0.3002 | 0.1501 | 0.0370 | -0.260 | 0.0790 | -0.171 | 0.0895 | 31 |
| V-Dem Judicial Constraints | 0.0038 | 0.09 | 0.9301 | 0.4651 | 0.0003 | -0.303 | 0.0485 | -0.206 | 0.0530 | 31 |
| V-Dem High Court Independence | -0.0011 | -0.14 | 0.8878 | 0.4439 | 0.0007 | -0.184 | 0.1603 | -0.145 | 0.1272 | 31 |
| V-Dem Liberal Democracy | -0.0418 | -1.05 | 0.3027 | 0.1514 | 0.0366 | -0.325 | 0.0373 | -0.210 | 0.0494 | 31 |

### With FX/commodity controls only (FX_Vol + CommodityBeta)

| Governance measure | gamma | t | p (2s) | p (1s) | R2 | N |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| WGI Rule of Law (est.) | -0.0116 | -1.06 | 0.2967 | 0.1484 | 0.1497 | 31 |
| WGI Rule of Law (0-100) | -0.0007 | -1.06 | 0.2967 | 0.1484 | 0.1497 | 31 |
| V-Dem Rule of Law | -0.0357 | -0.91 | 0.3714 | 0.1857 | 0.1403 | 31 |
| V-Dem Judicial Constraints | 0.0001 | 0.00 | 0.9974 | 0.4987 | 0.1140 | 31 |
| V-Dem High Court Independence | -0.0011 | -0.14 | 0.8888 | 0.4444 | 0.1147 | 31 |
| V-Dem Liberal Democracy | -0.0578 | -1.49 | 0.1482 | 0.0741 | 0.1812 | 31 |

### With FX/commodity + log(GDPpc) controls

| Governance measure | gamma | t | p (2s) | p (1s) | R2 | N |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| WGI Rule of Law (est.) | 0.0235 | 1.48 | 0.1524 | 0.0762 | 0.3410 | 30 |
| WGI Rule of Law (0-100) | 0.0014 | 1.48 | 0.1524 | 0.0762 | 0.3410 | 30 |
| V-Dem Rule of Law | 0.0752 | 1.43 | 0.1637 | 0.0819 | 0.3380 | 30 |
| V-Dem Judicial Constraints | 0.0558 | 1.35 | 0.1899 | 0.0950 | 0.3320 | 30 |
| V-Dem High Court Independence | 0.0085 | 1.14 | 0.2647 | 0.1324 | 0.3190 | 30 |
| V-Dem Liberal Democracy | -0.0008 | -0.02 | 0.9865 | 0.4933 | 0.2835 | 30 |

## Dependent variable: Full-control curvature (GPR+FX+Commodity)

| Governance measure | gamma | t | p (2s) | p (1s) | R2 | Spearman rho | p(1s) | Kendall tau | p(1s) | N |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| WGI Rule of Law (est.) | -0.0237 | -2.57 | 0.0155 | 0.0077 | 0.1858 | -0.344 | 0.0292 | -0.240 | 0.0295 | 31 |
| WGI Rule of Law (0-100) | -0.0014 | -2.57 | 0.0155 | 0.0077 | 0.1858 | -0.344 | 0.0292 | -0.240 | 0.0295 | 31 |
| V-Dem Rule of Law | -0.0646 | -1.78 | 0.0860 | 0.0430 | 0.0982 | -0.294 | 0.0540 | -0.193 | 0.0650 | 31 |
| V-Dem Judicial Constraints | -0.0281 | -0.71 | 0.4842 | 0.2421 | 0.0170 | -0.242 | 0.0953 | -0.158 | 0.1071 | 31 |
| V-Dem High Court Independence | -0.0042 | -0.58 | 0.5641 | 0.2820 | 0.0116 | -0.120 | 0.2607 | -0.080 | 0.2645 | 31 |
| V-Dem Liberal Democracy | -0.0289 | -0.76 | 0.4509 | 0.2254 | 0.0197 | -0.219 | 0.1188 | -0.128 | 0.1577 | 31 |

### With FX/commodity controls only (FX_Vol + CommodityBeta)

| Governance measure | gamma | t | p (2s) | p (1s) | R2 | N |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| WGI Rule of Law (est.) | -0.0162 | -1.81 | 0.0815 | 0.0407 | 0.3581 | 31 |
| WGI Rule of Law (0-100) | -0.0009 | -1.81 | 0.0815 | 0.0407 | 0.3581 | 31 |
| V-Dem Rule of Law | -0.0544 | -1.69 | 0.1024 | 0.0512 | 0.3492 | 31 |
| V-Dem Judicial Constraints | -0.0335 | -0.97 | 0.3420 | 0.1710 | 0.3043 | 31 |
| V-Dem High Court Independence | -0.0040 | -0.65 | 0.5240 | 0.2620 | 0.2912 | 31 |
| V-Dem Liberal Democracy | -0.0515 | -1.57 | 0.1277 | 0.0639 | 0.3406 | 31 |

### With FX/commodity + log(GDPpc) controls

| Governance measure | gamma | t | p (2s) | p (1s) | R2 | N |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| WGI Rule of Law (est.) | 0.0018 | 0.13 | 0.8991 | 0.4496 | 0.4135 | 30 |
| WGI Rule of Law (0-100) | 0.0001 | 0.13 | 0.8991 | 0.4496 | 0.4135 | 30 |
| V-Dem Rule of Law | 0.0056 | 0.12 | 0.9053 | 0.4527 | 0.4135 | 30 |
| V-Dem Judicial Constraints | 0.0034 | 0.09 | 0.9279 | 0.4640 | 0.4134 | 30 |
| V-Dem High Court Independence | 0.0029 | 0.45 | 0.6591 | 0.3296 | 0.4178 | 30 |
| V-Dem Liberal Democracy | -0.0076 | -0.19 | 0.8507 | 0.4253 | 0.4140 | 30 |