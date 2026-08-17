# Result 1 Report — Exchange-Rate and Commodity Controls in the GPR Tail Model

Nested conditional POT-GPD specifications, all on the **common sample** where
GPR, DXY, FX, GSCI, and WTI are all non-missing. For each specification, GPR is
conditioned into the tail; the LR test is H0: b_GPR = x_GPR = 0 (chi2(2), 10% crit = 4.605).

| Spec | Covariates (scale; shape) | N | LR>4.605 | Share | Dev b1<0 | Em b1>0 | mean b1 | median C |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| M1_GPR_only | GPR; GPR | 43 | 31 | 72% | 95% | 22% | -0.1031 | 0.0394 |
| M2_+DXY | GPR+DXY; GPR+DXY | 43 | 31 | 72% | 90% | 30% | -0.0955 | 0.0451 |
| M3_+GSCI | GPR+GSCI; GPR+GSCI | 43 | 28 | 65% | 80% | 22% | -0.0879 | 0.0356 |
| M4_+WTI | GPR+WTI; GPR+WTI | 43 | 28 | 65% | 90% | 17% | -0.0877 | 0.0256 |
| M5_+FX_bilateral | GPR+FX; GPR+FX | 43 | 29 | 67% | 90% | 17% | -0.0990 | 0.0269 |
| M6_+DXY+GSCI | GPR+DXY+GSCI; GPR+DXY+GSCI | 43 | 26 | 60% | 80% | 26% | -0.0854 | 0.0386 |
| M7_FULL_both | GPR+DXY+FX+GSCI+WTI; same | 43 | 27 | 63% | 85% | 39% | -0.0498 | 0.0156 |
| M8_FULL_scaleonly | GPR+DXY+FX+GSCI+WTI; GPR | 43 | 26 | 60% | 85% | 22% | -0.0917 | 0.0355 |

## H3 (governance dampening) — baseline vs control models

C_i = alpha + gamma * RuleOfLaw_i + e_i, on the significant-activation subset.
C is winsorized at the 97.5th percentile. One-sided p = two-sided/2.

| Model | gamma | t | p (2s) | p (1s) | R2 | N |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| M1_GPR_only | -0.0183 | -1.81 | 0.0800 | 0.0400 | 0.1019 | 31 |
| M6_+DXY+GSCI | -0.0168 | -1.82 | 0.0796 | 0.0398 | 0.1022 | 31 |
| M7_FULL_both | -0.0246 | -2.77 | 0.0096 | 0.0048 | 0.2095 | 31 |
| M8_FULL_scaleonly | -0.0192 | -1.82 | 0.0794 | 0.0397 | 0.1023 | 31 |