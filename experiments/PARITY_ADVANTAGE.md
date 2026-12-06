# Parity information: signal existence and strength

**Exploratory grid; expanded audit available:** the original 20-case sample at $n=16,m=12$ was high. All original values have been independently reproduced, and an additional 20,000-instance study is reported in [PARITY_STATISTICAL_AUDIT.md](PARITY_STATISTICAL_AUDIT.md). Its sample median success probability is **52.24609375%**, and **420/20,000 cases (2.1%)** have zero bias. The original raw data and summaries below are preserved. Use the expanded audit for estimates of the population mean and dispersion at these parameters. Throughout, $P_{\rm opt}=1/2+\beta$.

This second experiment is separate from the minimum-support search. It measures the **optimal information-theoretic advantage** in distinguishing a uniformly random even secret from a uniformly random odd secret, for fixed labels.

## Evaluated formula

Let `c[u]` be the number of binary vectors `x` satisfying `k·x = u mod N`, where `N=2^n`. Define

$$
\beta(\mathbf k)=2^{-m}\sum_{u=0}^{N/2-1}\sqrt{c[u]c[u+N/2]}.
$$

The optimal success probability is

$$
P_{\rm opt}=\frac12+\beta(\mathbf k).
$$

The theoretical derivation uses a decomposition into pairs of opposite residues and the Helstrom bound. The program also checks the formula on 18 small instances by directly constructing the even-secret and odd-secret density matrices and comparing the result with an eigenvalue calculation. A nineteenth check uses the analytical example below.

## Data computation

The counts are computed by dynamic programming:

$$
c_0[0]=1,\qquad
c_{j+1}[u]=c_j[u]+c_j[u-k_{j+1}].
$$

All counts are exact `int64` integers; their total does not exceed `2^24` in this experiment. Square roots and the final sum are evaluated in `float64`, so the value of `beta` is numerical rather than a formal certificate using exact arithmetic.

Checks on `n`, labels, the parameter grid, the seed, and the number of trials are shared with the first script. In addition, the limit `m<63` is checked **before** allocating the table or starting the DP, so the total `2^m` remains representable in `int64`. The `count_arithmetic` metadata field reports the maximum `m` of the requested grid, including when custom arguments are supplied.

The DP requires `O(m 2^n)` time and `O(2^n)` memory: **the computation is exponential in n**. The program evaluates the performance of the optimal measurement without constructing an efficient circuit that implements it.

## Reproduction and files

```bash
python parity_advantage.py --seed 2026120602 --trials 20
```

- `parity_advantage.py`: executable script importing the local solver `signed_relations.py`.
- `parity_advantage_raw.csv`: 300 instances with labels, bias, and optimal success probability.
- `parity_advantage_summary.json`: metadata, aggregated results, and the analytical example.

Grid: `n=8,12,16`; `m=8,12,16,20,24`; 20 trials per pair. Recorded runtime of the latest execution: **0.828 seconds**. Minimum support is also computed on this grid for `m≤20`; for `m=24`, it is marked `not_computed`, which is distinct from the absence of a relation.

## Historical exploratory results for n=16 (20 cases per setting)

| m | Trials | Trials with zero bias | Median bias | Median optimal success probability | Median minimum support, where computed and a relation exists |
|---:|---:|---:|---:|---:|---:|
| 8 | 20 | 20 | 0 | 0.500000 | No relation |
| 12 | 20 | 0 | 0.033213 | 0.533213 | 6 |
| 16 | 20 | 0 | 0.306236 | 0.806236 | 5 |
| 20 | 20 | 0 | 0.493348 | 0.993348 | 4 |
| 24 | 20 | 0 | 0.499646 | 0.999646 | Not computed |

These are frequencies and medians over the original finite sample, not asymptotic guarantees. In particular, the zero in the $m=12$ row means zero of those 20 cases, not impossibility of a zero-bias instance. The labels are newly sampled rather than reused from the first experimental grid; support medians need not agree exactly between independent experiments.

### Expanded reference at n=16, m=12

| Dataset | Cases | Zero-bias cases | Mean bias | Median bias | Median optimal success |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original pilot | 20 | 0 | 0.04312833447 | 0.03321328871 | 53.32132887% |
| Expanded audit | 20,000 | 420 (2.1%) | 0.03022703784 | 0.02246093750 | 52.24609375% |

The 4.8% comparison in the audit is the fraction of 1,000 disjoint groups of 20 whose median reaches the pilot median. It is not the fraction of individual instances exceeding that value, nor a preregistered hypothesis-test result.

## A counterexample to the sufficiency of existence alone

For `N=64` and

$$
\mathbf k=(1,2,4,8,17),
$$

the sum of all labels is 32, and the minimum support of a relation with target 32 is 5. The possible binary subset sums are the integers `0,…,15` and `17,…,32`, each occurring once. The only pair of residues separated by 32 is therefore `(0,32)`:

$$
\beta=\frac1{32},\qquad
P_{\rm opt}=\frac{17}{32}=0.53125.
$$

The relation exists, but the optimal accuracy on this block is only slightly above random guessing. This makes the following distinctions concrete:

1. existence of a relation;
2. amount of useful information;
3. cost of finding the relation;
4. cost of implementing the measurement.

The metric `r_min` primarily addresses the first point. The metric `beta` addresses the second; neither alone resolves the third or fourth.

## Figure generation

```bash
python generate_figures.py
```

The script reads the two exploratory JSON summaries and the expanded-audit summary, then regenerates `dcp_relations_parity.png` and `dcp_relations_parity.svg`. In the parity panel, lines show pilot medians and shaded bands show pilot minima and maxima, not confidence intervals. A separate marker shows the 20,000-case audit median at $n=16,m=12$. The figure metadata records the plotting-library version and all source, input, and output hashes.
