# Statistical audit of the n = 16, m = 12 parity result

## Question and conclusion

The original experiment reported a median parity bias of approximately 0.033213 on 20 instances. The expectation bound is

$$
\mathbb E\beta\le\frac{2^{12}-1}{2\cdot2^{16}}
=0.03124237060546875.
$$

A sample median above an upper bound on the population mean is not a contradiction. Nevertheless, the small sample warranted an independent audit.

The audit reproduced every one of the original 20 values and evaluated **20,000 additional instances** by a separate counting algorithm. The larger sample has mean bias **0.03022703784**, below the bound. The original sample lies toward the upper tail of the distribution of 20-instance samples; it is not representative of the larger sample. The suggested Poisson estimate substantially understates the variability because antipodal subset-sum pairs occur in correlated groups.

The original data have been preserved. This supplementary dataset does not silently replace any row in the earlier experiment.

## Independent computation and reproducibility

For each new label vector, the audit explicitly enumerates all $2^{12}=4096$ Boolean subset sums, then counts their residues with `numpy.bincount`. This differs from the original dynamic program, which updates an array indexed by all residues after adding each label.

The label generator is `numpy.random.default_rng`, using PCG64 and seed **2026120603**. Each label is drawn with `rng.integers(0, 65536, size=12, dtype=np.int64)`: the upper endpoint is excluded, so the intended distribution is uniform over all of $\mathbb Z_{65536}$. The pseudorandom stream is newly seeded and separate from the original experiment.

Counts and pair counts are exact integers. Square roots and the final bias are evaluated in `float64`, as in the original experiment. Every original row was compared with the new enumeration, and the first 100 new rows were compared with the original dynamic program: **120 cross-checks passed**. The audit also checks the relevant lower and upper bounds on every new instance.

From the repository root:

```bash
python experiments/parity_statistical_audit.py --seed 2026120603 --trials 20000
```

Files:

- `parity_statistical_audit.py`: computation, cross-checks, summaries, and sample-group analysis.
- `parity_statistical_audit_raw.csv`: all 20,000 label vectors, biases, pair counts, and collision statistics.
- `parity_statistical_audit_summary.json`: summary statistics, all original-case recalculations, software versions, source/data hashes, and the exact moment formulas used for comparison.

The recorded environment is Python 3.12.16 and NumPy 2.3.5. The calculation takes approximately five seconds in the recorded environment; the JSON contains the precise run time, which is machine dependent. The hashes identify the exact sources and datasets used.

## Original and expanded results

All quantities in the following table are biases above the random-guessing baseline, expressed in probability units. For example, a bias of 0.03 corresponds to a success probability of 0.53.

| Statistic | Original 20 instances | New 20,000 instances |
| --- | ---: | ---: |
| Mean bias | 0.04312833447 | 0.03022703784 |
| Median bias | 0.03321328871 | 0.02246093750 |
| Sample standard deviation | 0.03445401413 | 0.02932503588 |
| Estimated standard error of the mean | 0.00770415177 | 0.00020735932 |

The distribution is right-skewed. In the new dataset, the 5th and 95th percentiles are approximately 0.001953 and 0.082505. There are 420 zero-bias instances out of 20,000, and the largest bias is 0.5. Reporting only the original median concealed this variability.

Using $P_{\rm opt}=1/2+\beta$, the expanded sample has **mean optimal success 53.02270378%** and **median optimal success 52.24609375%**. The zero-bias fraction is **2.1%**; the fraction with a signed relation is **97.9%**. These are sample summaries, not exact population probabilities. The corresponding pilot median success was 53.32132887%, not the median of this larger audit.

### Uncertainty in the larger-sample mean

A conventional normal approximation gives the following 95% interval for the population mean bias:

$$
[0.02982062105,\;0.03063345463].
$$

This is an asymptotic statistical approximation, not an exact coverage statement for a finite sample. For comparison, applying Hoeffding's inequality with $0\le\beta\le1/2$ gives the more conservative 95% interval

$$
[0.02542542388,\;0.03502865180].
$$

The exact moments and the mean lower bound derived below provide a stronger nonasymptotic interval. Since $\beta\le Z$ and $\mathbb E\beta\ge\ell\ge0$,

$$
\operatorname{Var}(\beta)\le\mathbb E Z^2-\ell^2
=v=0.0010525952334290152.
$$

For $K=20000$, $B=1/2$, and $t=\ln40$, Bernstein's inequality gives a two-sided 95% radius

$$
x=\frac{Bt}{3K}+
\sqrt{\frac{2vt}{K}+\left(\frac{Bt}{3K}\right)^2}
=0.00065462742.
$$

The resulting interval for the population mean is

$$
\boxed{[0.02957241042,\;0.03088166526].}
$$

The variance bound used here is analytic, not fitted to the observed sample. Thus the Bernstein guarantee does not require the normal approximation used by the first interval.

The Hoeffding and Bernstein calculations assume independent random instances and concern the underlying exact bias; the reported endpoints are rounded floating-point evaluations, not formal numerical certificates. The pseudorandom simulation is an empirical check of the theory, not a replacement for its proof.

## How unusual was the original sample?

The 20,000 new instances were split into **1,000 disjoint groups of 20**. These groups are independent samples under the sampling model. No bootstrap reuse is involved.

- **48 of 1,000 groups** had a median at least as large as the original median: empirical frequency **4.8%**. The approximate 95% Wilson interval for this frequency is **3.64%–6.31%**.
- **37 of 1,000 groups** had a mean at least as large as the original mean: empirical frequency **3.7%**, with approximate 95% Wilson interval **2.70%–5.06%**.
- The sample standard deviation of the 1,000 group medians was **0.00568372**, or **0.568 percentage points**. This is roughly eight times the proposed fluctuation scale of 0.07 percentage points.

Thus the original sample is high, and the expanded experiment materially improves the estimate. These empirical tail frequencies are not the result of a pre-registered hypothesis test: the parameter setting and thresholds were selected after the original results were inspected.

### Figure and reproduction

![Individual biases and medians of disjoint groups](statistical_audit_distribution.png)

The left panel displays the individual-instance bias distribution. Its final bin aggregates all values at least 0.15, including the 0.5 extremes. The right panel displays medians of the 1,000 disjoint groups. The expectation bound is deliberately marked only on the left: it is not a bound on a sample median.

From the repository root:

```bash
python -m pip install -r requirements-plots.txt
python experiments/statistical_audit_figures.py
```

This regenerates `statistical_audit_distribution.png`, `statistical_audit_distribution.svg`, and `statistical_audit_figures_metadata.json`. The metadata records the input, source, and output hashes. The recorded plotting version is Matplotlib 3.10.8.

## Why the naive Poisson model fails

Define the exact antipodal pair count and its normalized form by

$$
C(\mathbf k)=\sum_{u=0}^{N/2-1}c[u]c[u+N/2],
\qquad Z(\mathbf k)=2^{-m}C(\mathbf k).
$$

The bias satisfies

$$
2^{-m}\#\{0\le u<N/2:c[u]c[u+N/2]>0\}\le\beta(\mathbf k)
\le\min\{1/2,Z(\mathbf k)\}.
$$

The variable $Z$ is an upper bound, not a success bias; it can exceed $1/2$.

Even if most occupied residues have count one, different subset-sum pairs are not independent. A signed relation of support $h$ generates $2^{m-h}$ antipodal Boolean pairs, because each unused coordinate can be set to either zero or one in both strings. One relation therefore produces a group of pair events simultaneously.

For example, a label equal to $N/2$ creates $2^{m-1}$ such pairs at once. This rare event is incompatible with a model in which each of the approximately 128 expected pairs appears as an independent Poisson event.

The exact moments make the difference quantitative. For independent uniform labels and $N=2^n$, write $A=(3/2)^m-1$. Then

$$
\mathbb E Z=\frac{2^m-1}{2N},
$$

$$
\operatorname{Var}(Z)
=\frac{A}{2N}
+\frac{(2^m-1)/4-A}{N^2}.
$$

One way to obtain this variance is to write $Z$ as a weighted sum of signed-relation indicators modulo overall sign. Any two indicators with different supports are independent; this does not assert mutual independence of larger collections. Distinct sign classes on the same support have joint probability $2/N^2$, rather than $1/N^2$, and their covariance must be retained.

For the audited parameters:

| Quantity | Exact theory | New sample |
| --- | ---: | ---: |
| Mean of $Z$ | 0.03124237061 | 0.03135635986 |
| Standard deviation of $Z$ | 0.03134429758 | 0.03143350084 |

The sample mean of $Z$ is approximately 0.51 estimated standard errors above its exact expectation. The agreement of the first two moments provides a check of the sampling, normalization, and factor of two.

A Poisson model with the correct pair-count mean would predict a standard deviation of approximately **0.00276180** for $Z$. The exact value is **11.35 times larger**. This is a structural dependence effect, not a floating-point artifact or a missing factor in the parity formula.

## A rigorous bracket for the population mean

Counting configurations of three distinct Boolean assignments gives a quantitative lower bound. Let $\mu=(2^m-1)/(2N)$. The mathematical analysis establishes

$$
\mu-\left(1-\frac1{\sqrt2}\right)
\frac{(2^m-1)(2^m-2)}{N^2}
\le\mathbb E\beta\le\mu.
$$

For $n=16,m=12$, this becomes

$$
\boxed{0.03009909431\ \le\ \mathbb E\beta\ \le\ 0.03124237061.}
$$

These are mathematical population-mean bounds, not a statistical confidence interval. The decimal endpoints are rounded evaluations of the displayed formula. The new sample mean, 0.03022703784, lies inside this bracket. The [moment appendix](../docs/parity_moments.md) provides the full derivations.

## Interpretation

The recalculation found no discrepancy in the original labels, subset-sum counts, bias formula, or stored numerical values. It did show that a sample of 20 instances is too variable to characterize this distribution reliably. Future comparisons should report the mean, standard deviation, sample count, and uncertainty alongside the median.

The larger-sample result is consistent with the expectation upper bound. It does not prove a new quantum algorithm, an efficient implementation of the optimal measurement, or an asymptotic transition beyond the established dihedral measurement theory.
