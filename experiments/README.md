# Signed modular relations: an exact experiment

## Research question

For independent uniform labels `k_i` in `Z/(2^n Z)`, find the minimum support of a vector

$$
\delta\in\{-1,0,1\}^m,\qquad
\sum_i\delta_i k_i\equiv 2^{n-1}\pmod{2^n}.
$$

The support is the number of nonzero coefficients. If no relation exists, the result is `no_relation`, rather than a lower bound caused by a search cutoff.

## Files

- `signed_relations.py`: algorithm, validation, and reproduction procedure.
- `signed_relations_raw.csv`: all 2,000 instances, including labels, minimum support, witness, and solver runtime.
- `signed_relations_summary.json`: histograms, seed, versions, platform, runtime, and SHA256 hash of the source used.
- `signed_relations_cdf.csv`: empirical cumulative frequencies and the theoretical union bound for each support size.

## Reproduction

Python 3 and NumPy are required. The recorded computation used Python 3.12.16 and NumPy 2.3.5.

```bash
python signed_relations.py --seed 2026120601 --trials 100
```

The default settings are `n = 8, 12, 16, 20, 24` and `m = 12, 16, 20, 22`. Labels are drawn using `numpy.random.default_rng` with the PCG64 generator. The combinatorial results are reproducible; runtimes depend on the machine.

The program rejects noninteger inputs, labels outside `[0,2^n)`, `n<1`, `n>62`, grids with `m≤0`, `trials≤0`, and negative seeds. The upper limit on `m` ensures that ternary indices are representable (`m≤78` on this 64-bit platform); it does not imply that grids near this limit are computationally feasible. The congruence certificate uses Python integers to avoid overflow in the final dot product.

## Why the solver is exact

The variables are split into two halves. **All** assignments in `{-1,0,1}` are enumerated for each half. A minimum-weight assignment is retained for each residue. This cannot discard a better solution: for a fixed residue, a heavier assignment cannot improve any pairing with the other half. All residue pairs summing to the target are then examined, and their combined weight is minimized.

The solver reconstructs a witness for every solution found and verifies both its weight and its congruence. The tables have exponential complexity in the number of labels: approximately `3^(m/2)` assignments per half, plus sorting. This is not a polynomial-time algorithm for the general problem.

Before the experiment, 106 checks are performed: 100 instances compared with independent enumeration of all `3^m` assignments, and 6 fixed examples. The checks include instances without a relation, zero and repeated labels, and congruences requiring multiple variables.

## Results

Total recorded runtime of the latest execution: **21.97 seconds**. Each row represents 100 independent instances. The median and range are calculated **only over instances with a relation**.

| n | m | Relation found | No relation | Median support, if a relation exists | Range, if a relation exists |
|---:|---:|---:|---:|---:|---:|
| 8 | 12 | 100 | 0 | 3 | 1–4 |
| 8 | 16 | 100 | 0 | 2 | 1–3 |
| 8 | 20 | 100 | 0 | 2 | 1–3 |
| 8 | 22 | 100 | 0 | 2 | 1–3 |
| 12 | 12 | 100 | 0 | 4 | 2–6 |
| 12 | 16 | 100 | 0 | 4 | 1–5 |
| 12 | 20 | 100 | 0 | 3 | 2–4 |
| 12 | 22 | 100 | 0 | 3 | 2–4 |
| 16 | 12 | 100 | 0 | 6 | 2–9 |
| 16 | 16 | 100 | 0 | 5 | 2–6 |
| 16 | 20 | 100 | 0 | 5 | 3–6 |
| 16 | 22 | 100 | 0 | 4 | 2–5 |
| 20 | 12 | 20 | 80 | 8.5 | 4–10 |
| 20 | 16 | 100 | 0 | 7 | 4–9 |
| 20 | 20 | 100 | 0 | 6 | 4–7 |
| 20 | 22 | 100 | 0 | 6 | 4–7 |
| 24 | 12 | 1 | 99 | 8 | 8–8 |
| 24 | 16 | 71 | 29 | 10 | 6–14 |
| 24 | 20 | 100 | 0 | 8 | 4–10 |
| 24 | 22 | 100 | 0 | 7 | 4–9 |

Conditional medians for settings with many insoluble instances do not provide a guarantee over all instances. In particular, the median of 8 for `n=24,m=12` comes from **a single** instance out of 100.

Likewise, the `n=16,m=12` row reports relations in all **100 cases of this exploratory support study**, not in every possible instance. A separate [20,000-case parity audit](PARITY_STATISTICAL_AUDIT.md) at the same parameters contains **420 cases without a relation (2.1%)**. These studies use different documented streams; their finite-sample counts need not agree.

## Comparison with the probability bound

For each fixed nonzero vector with coefficients `-1,0,1`, the modular sum is uniform: at least one coefficient is `+1` or `-1`, which is invertible modulo `2^n`. Moreover, `delta` and `-delta` define the same event, because the target `2^(n-1)` is its own additive inverse modulo `2^n`. Therefore,

$$
\Pr[r_{\min}\le r]
\le
\min\!\left\{1,\frac1{2^n}\sum_{j=1}^{\min(r,m)}\binom mj2^{j-1}\right\}.
$$

Independence between these events is not required. The CDF file reports this upper bound and the empirical frequency. An empirical frequency over 100 trials can exceed the bound on the **true probability** because of statistical fluctuations; this would not refute the theorem.

## Interpretation

1. Increasing the number of labels makes relations and small supports more common.
2. The existence of a relation, efficient discovery of that relation, and construction of an effective quantum measurement are three different questions.
3. Minimum support provides a necessary condition on the number of qubits that must enter the causal cone of a single output in the unitary two-qubit-gate model. It does not by itself show that a measurement at that depth has a useful success probability.
4. Data up to `n=24` do not establish the asymptotic tightness of the depth bound. The solver used here is exponential in `m`.
5. This experiment does not simulate a quantum circuit; it studies the combinatorial relations among the labels exactly.

For example, for `n=24,m=22`, the median support of 7 implies only a necessary condition of at least `ceil(log2(7))=3` layers of two-qubit gates for a single output. It does not provide a three-layer circuit or a guarantee on its accuracy.

## Reproducible figure

```bash
python generate_figures.py
```

The command reads the two exploratory JSON summaries and the expanded-audit summary, then produces `dcp_relations_parity.png` and `dcp_relations_parity.svg`. Panel A shows the minimum-support CDF at `n=24`, keeping instances without a relation in the denominator. Panel B shows the pilot median optimal success probability for `n=8,12,16`; the bands represent the **observed** pilot minimum and maximum, not confidence intervals. A separate marker identifies the 20,000-case audit median at `n=16,m=12`. `figures_metadata.json` records the plotting version and hashes of all sources, data, and images.
