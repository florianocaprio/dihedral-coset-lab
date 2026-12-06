# Dihedral Coset Lab

Reproducible experiments, mathematical derivations, and a Lean 4 formal core for studying parity information in the **Dihedral Coset Problem (DCP)**.

**Current result:** finite-size moment formulas and probability bounds that quantify the difference between the existence of parity information and the strength of the available signal. The parity/subset-sum connection and information threshold come from established work. This repository does not establish a polynomial-time DCP algorithm, a quantum computational advantage, an attack on ML-KEM, or a reduction from general 0–1 ILP to DCP.

The central distinction is between:

1. existence of a signed relation between known Fourier labels;
2. statistical information obtainable from a block of phase states;
3. cost of finding a useful relation or implementing a useful measurement.

## Start here

| Resource | Purpose |
| --- | --- |
| [Mathematical note](docs/mathematical_note.md) | Definitions, proofs, circuit model, and precise limitations |
| [Response to the review](docs/review_response.md) | Main corrections and interpretation of the results |
| [Response to the statistical review](docs/second_review_response.md) | Independent 20,000-instance audit, probability guarantees, and scope corrections |
| [Exact moments and probability bounds](docs/parity_moments.md) | Pair-count covariances, a lower mean-bias bound, and finite-sample confidence guarantees |
| [Bibliography audit](docs/bibliography.md) | Primary references and version dates checked on 6 December 2026 |
| [Signed-relation experiment](experiments/README.md) | Exact minimum-support search on 2,000 random instances |
| [Parity-information experiment](experiments/PARITY_ADVANTAGE.md) | Optimal statistical bias on 300 random instances |
| [Expanded statistical audit](experiments/PARITY_STATISTICAL_AUDIT.md) | Original observations, independent replication, dispersion, and all 20,000 new records |
| [Lean formalization](formal/README.md) | Exact scope, pinned dependencies, and compilation instructions |

If the rendered mathematical note does not load, its [plain source](https://raw.githubusercontent.com/florianocaprio/dihedral-coset-lab/main/docs/mathematical_note.md) is available directly.

## Statistical audit update

Throughout this repository, **$\beta=P_{\rm opt}-1/2$**, so success probability is **$P_{\rm opt}=1/2+\beta$**. Bias and success probability must not be interchanged.

At $n=16,m=12$, the original 20 observations were independently reproduced. The expanded audit uses **20,000 additional label instances** from the documented PCG64 stream; the intended sampling model has independent uniform labels.

| Statistic at $n=16,m=12$ | Exploratory 20-case sample | Expanded 20,000-case audit |
| --- | ---: | ---: |
| Mean bias $\beta$ | 0.04312833447 | 0.03022703784 |
| Median bias $\beta$ | 0.03321328871 | 0.02246093750 |
| Mean optimal success probability | 54.31283345% | 53.02270378% |
| Median optimal success probability | 53.32132887% | 52.24609375% |
| Instances without parity information | 0/20 | 420/20,000 (2.1%) |

The audit median is a sample statistic, not the exact population median. The observation that all 20 pilot cases had a relation does not extend to all label vectors. Among 1,000 disjoint groups of 20 audit cases, 48 group medians reached or exceeded the pilot median (an exploratory frequency of 4.8%).

The original small sample was high and should remain identified as exploratory. The new mean lies within the proved population-mean interval

$$
0.0300990943073\ldots\le\mathbb E\beta\le0.03124237060546875.
$$

The upper endpoint is an expectation bound, not a bound on every observation or sample median. Exact second moments show that an independent-pair Poisson approximation substantially underestimates dispersion. The [audit](experiments/PARITY_STATISTICAL_AUDIT.md) includes sample statistics, independent groups of 20, a Bernstein confidence interval based on an analytic variance bound, and reproducible raw data. The [proof appendix](docs/parity_moments.md) derives the formulas. The original datasets have been preserved.

![Expanded audit: individual biases and medians of groups of 20](experiments/statistical_audit_distribution.png)

The audit figure uses the same $\beta=P_{\rm opt}-1/2$ convention as the table. The original median is an empirical comparison threshold, not a population estimate to substitute for the expanded audit.

## Main formula

Let $N=2^n$, with known labels $\mathbf k=(k_1,\ldots,k_m)$ in $\mathbb Z_N$. The input phase states are

$$
|\Phi_{\mathbf k,s}\rangle
=2^{-m/2}\sum_{x\in\{0,1\}^m}
e^{2\pi i s(\mathbf k\cdot x)/N}|x\rangle.
$$

Let $c[u]$ count Boolean vectors whose subset sum is $u$ modulo $N$. With a uniform prior on the secret, the optimal probability of identifying its parity is

$$
P_{\rm opt}(\mathbf k)=\frac12+
2^{-m}\sum_{u=0}^{N/2-1}\sqrt{c[u]c[u+N/2]}.
$$

The two parity ensembles are distinguishable exactly when there is a vector $\delta\in\{-1,0,1\}^m$ such that $\delta\cdot\mathbf k=N/2\pmod N$. Existence alone does not ensure a useful bias or an efficient measurement.

For example, $N=64$ and $\mathbf k=(1,2,4,8,17)$ have a relation of minimum support 5, but $P_{\rm opt}=17/32$.

These observations are studied in the established literature on optimal dihedral measurements. No novelty is claimed for the general connection to subset sum; see [the note](docs/mathematical_note.md) and [the bibliography](docs/bibliography.md).

For independent uniform labels, the note also proves the signal-weighted bound

$$
\mathbb E\beta_J\le\min\left(\frac12,\frac1{2N}\sum_{j=1}^{r}\binom mj\right)
$$

for any block $J$ of at most $r$ phase qubits chosen as a function of all labels. This also applies to the backward cone of one output in the explicitly stated two-qubit unitary circuit model.

### Exploratory parameter grid

![Exploratory relation and parity grids, with the expanded audit point identified](experiments/dcp_relations_parity.png)

The curves in panel B retain the original **20 cases per setting**. The separately marked audit at $n=16,m=12$ has median success **52.24609375%**, compared with **53.32132887%** in the pilot. Other grid settings have not been expanded to 20,000 cases.

## Reproduce the numerical results

The recorded environment is Python 3.12.16 and NumPy 2.3.5. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python experiments/signed_relations.py --seed 2026120601 --trials 100 --output-dir results/local/signed
python experiments/parity_advantage.py --seed 2026120602 --trials 20 --output-dir results/local/parity
python experiments/parity_statistical_audit.py --seed 2026120603 --trials 20000 --output-dir results/local/audit
python experiments/verify_moment_identities.py --output results/local/moment_identity_checks.json
```

The committed reference data remain in `experiments/`. The two original experiment scripts run independent small-case checks before the experiments and record the seed, software versions, source SHA256, and timings. The statistical audit cross-checks its separate enumeration against the original dynamic program; the moment checker uses exhaustive exact arithmetic. Labels and witnesses are retained in the raw CSV files. Numerical results are reproducible; wall times are machine dependent.

The expanded audit independently enumerates Boolean subset sums and checks 120 instances against the original dynamic program. The moment-identity checker exhausts 5,050 small label vectors across 12 settings and verifies the mean, variance, and collision-triple identities with exact rational arithmetic.

For the small-case checks only:

```bash
python -c "import sys; sys.path.insert(0, 'experiments'); from signed_relations import validation; from parity_advantage import validate; print('relation checks:', validation(2026120602)); print('parity checks:', validate(2026120603)[0])"
```

The signed-relation solver enumerates exponentially many half-assignments, approximately $3^{m/2}$ per half. The parity evaluator uses $O(m2^n)$ time and $O(2^n)$ memory. Neither is intended for cryptographic parameter sizes. Integer counts are exact within the documented input limits; square roots in the parity bias use floating-point arithmetic.

To regenerate the figure from the committed summaries:

```bash
python -m pip install -r requirements-plots.txt
python experiments/generate_figures.py
python experiments/statistical_audit_figures.py
```

In the exploratory-grid figure, shaded bands show observed minima and maxima of the pilot samples, not confidence intervals; the audit is a separate marker. The statistical-audit figure uses histograms of individual biases and group medians. Figure metadata record the hashes of all inputs and outputs.

The [revision provenance](docs/revision_provenance.md) records the relationship between the historical experiment revisions `48c2d8f` and `7f529b5` and the separate manuscript repository.

## Reproduce the formal check

The formal project pins Lean **4.19.0** and a specific Mathlib commit. With Lean's `elan` installer available:

```bash
cd formal
lake exe cache get Mathlib/Analysis/SpecialFunctions/Complex/CircleAddChar.lean Mathlib/Tactic.lean
lake build
lake env lean DCPParity.lean
```

Read [formal/README.md](formal/README.md) for the exact theorem inventory and audit. The formalized results concern finite Fourier sums, parity kernels, and signed witnesses. The circuit light-cone argument, Helstrom trace-norm calculation, concentration bounds, and experiment correctness are proved or checked separately and are not certified by this Lean file.

## Research direction

A useful next algorithm must exploit a substantial portion of the parity signal with a justified total resource cost. Finding one relation is not enough. Any proposed improvement must account for classical preprocessing, quantum gates and depth, number of phase-state samples, memory, success probability, and failed postselection branches.

The current material is a reproducible research note and a basis for further work. A future research paper must identify its contribution relative to existing optimal-measurement and sieve results.
