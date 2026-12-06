# Response to the statistical review

6 December 2026.

## Outcome

The request for a larger sample and fuller descriptive statistics was justified. The original 20 cases at $n=16,m=12$ were high, and presenting only their median did not adequately describe their dispersion. All 20 stored values have now been independently reproduced. An additional 20,000-instance study gives a mean bias below the theoretical expectation bound. No arithmetic or label-sampling defect was found in the checks performed.

The review's independent-pair Poisson estimate does not describe the dependence structure of the data. A signed relation generates a group of Boolean pairs together, and exact second moments quantify the additional dispersion. The review also overstates the need for concentration as a prerequisite for a rigorous theorem: the existing exponential expectation bound already yields an exponential-probability exclusion through Markov's inequality.

The [mathematical note](mathematical_note.md), [moment appendix](parity_moments.md), and [statistical audit](../experiments/PARITY_STATISTICAL_AUDIT.md) contain the detailed arguments and reproducible records. The [plain mathematical-note source](https://raw.githubusercontent.com/florianocaprio/dihedral-coset-lab/main/docs/mathematical_note.md) is available directly if the rendered repository page does not load.

## 1. Numerical audit

The original computation used uniform pseudorandom integer draws in $[0,2^{16})$, retained all labels, and used $N=65536$ throughout. The new calculation explicitly enumerates all $2^{12}$ Boolean subset sums and forms the residue counts with a histogram. This is independent of the original residue-count dynamic program.

All 20 original cases agree with the independent implementation. The first 100 new cases were also checked against the original dynamic program. The expanded run uses seed `2026120603` and contains 20,000 label vectors, all retained in the raw CSV.

| Bias statistic | Original 20 instances | Independent 20,000 instances |
| --- | ---: | ---: |
| Mean | 0.04312833447 | 0.03022703784 |
| Median | 0.03321328871 | 0.02246093750 |
| Sample standard deviation | 0.03445401413 | 0.02932503588 |
| Estimated standard error of the mean | 0.00770415177 | 0.00020735932 |

The upper bound is

$$
\mathbb E\beta\le\frac{4095}{131072}=0.03124237060546875.
$$

It concerns a population mean. It is not a deterministic ceiling on an individual observation, a sample mean, or a sample median. The expanded mean is below it; the original sample was unrepresentative on the high side.

To assess the scale of twenty-case fluctuations without assuming a Poisson model, the new observations were partitioned into 1,000 disjoint groups of 20. Of these, 48 had a median at least as large as the original median, and 37 had a mean at least as large as the original mean. These empirical frequencies, 4.8% and 3.7%, are exploratory reference frequencies rather than pre-registered hypothesis-test p-values. The standard deviation of the group medians was 0.00568372, or 0.568 percentage points, substantially larger than the review's proposed 0.07 percentage-point scale.

The original data have not been replaced, filtered, or relabeled. Their small-sample status is now prominent in the documentation.

## 2. Why sparse occupancies do not justify independent Poisson pair counts

Let

$$
T=\sum_{u=0}^{N/2-1}c[u]c[u+N/2],\qquad Z=2^{-m}T.
$$

Although $\beta\le Z$, $Z$ is a normalized pair count and is not itself a success probability. It can exceed $1/2$.

A relation of support $h$ produces $2^{m-h}$ antipodal Boolean pairs simultaneously. Even when most nonzero fiber counts equal one, these pair events are not independent. Their common signed difference is an exact algebraic dependence.

The appendix proves

$$
\operatorname{Var}Z
=\frac{(3/2)^m-1}{2N}
+\frac{(2^m-1)/4-((3/2)^m-1)}{N^2}.
$$

For the disputed parameters, the exact standard deviation of $Z$ is 0.03134430. An independent-pair Poisson approximation with the same mean predicts approximately 0.00276180. The discrepancy is a factor of 11.35. The observed standard deviation of $Z$ in the expanded sample is 0.03143350.

This calculation addresses the pair-count model. It does not identify the variance of $Z$ with the variance of $\beta$, or infer the distribution of a sample median from either variance alone.

## 3. A proved population-mean bracket and a finite-sample interval

Put $M=2^m$ and $\kappa=1-1/\sqrt2$. For nonnegative integer fiber counts $a,b$,

$$
ab-\sqrt{ab}\le\kappa\,ab(a+b-2).
$$

The integer factor $ab(a+b-2)$ counts collision configurations involving three distinct Boolean assignments; $\kappa$ weights that count. Their exact expected count follows from a two-equation system with an invertible $2\times2$ minor. The resulting bound is

$$
\max\left\{0,\frac{M-1}{2N}-\kappa\frac{(M-1)(M-2)}{N^2}\right\}
\le\mathbb E\beta\le\min\left\{\frac12,\frac{M-1}{2N}\right\}.
$$

At $n=16,m=12$,

$$
0.030099094307310365\ldots
\le\mathbb E\beta
\le0.03124237060546875.
$$

These are mathematical bounds, independent of the new sample. The observed mean lies within them.

Combining the lower mean bound with $\mathbb E\beta^2\le\mathbb EZ^2$ also gives an analytic variance upper bound. Bernstein's inequality then yields a 95% sample-mean confidence interval

$$
[0.02957241042,\;0.03088166526]
$$

for the new run under the independent-uniform sampling model. This uses a proved variance bound, not a variance estimated from the sample. The audit also reports the wider Hoeffding interval and a narrower normal-approximation interval with its approximation status explicit. Decimal endpoints and square roots are evaluated numerically; these are not exact-real certificates from Lean.

The mean, variance, and collision-triple identities have also been checked by exhausting 5,050 label vectors across 12 small parameter settings, using exact rational arithmetic. These finite checks supplement the general proofs.

## 4. Expectation, high probability, and Paley–Zygmund

The review is correct that Markov gives $\Pr[\beta\ge t]\le\mathbb E\beta/t$. When the expectation is exponentially small, this already gives a strong high-probability statement. In particular, for $m\le(1-\varepsilon)n$,

$$
\Pr[\beta\ge2^{-\varepsilon n/2}]
\le2^{-\varepsilon n/2-1}.
$$

Thus a stronger concentration theorem is not necessary for this negative result. It may still be useful for describing behavior near the critical density. Publishability is a separate matter of novelty and significance, rather than a requirement to use a particular probability inequality.

Paley–Zygmund addresses a different question: it gives a lower bound on the probability that a nonnegative variable reaches a positive fraction of its mean. It does not, by itself, prove tight concentration or success with high probability. The appendix applies a second-moment argument to the actual bias using its proved mean lower bound; it does not transfer a lower bound from $Z$ to $\beta$ merely because $\beta\le Z$.

The occupied-fiber bound suggested in the review,

$$
\beta\ge2^{-m}\#\{0\le u<N/2:c[u]c[u+N/2]>0\},
$$

is correct and is recorded explicitly in the appendix.

## 5. Scope of the shallow result and multiple outputs

The full-state low-density exclusion is known. Bacon–Childs–van Dam, Section 7, is the direct reference for the parity-information threshold; we do not claim a new sampling threshold [B1]. The restriction on a label-selected cone is a different specialization: it remains informative when the total number of available samples is larger than $n$ but the selected block is small.

For example, with $n=64$, $m=128$, and depth $d=2$, a single-output unitary cone contains at most four input phase qubits, and its average parity bias is bounded by approximately $2.9863\times10^{-13}$. Here $m>n$; the global sample shortage is not the reason for the restricted-output bound. This observation does not establish novelty or rule out more general architectures.

The restriction to one output remains essential. Phase samples are independent conditional on the full secret $s$, but their parity-conditioned mixtures need not factor. Consequently, separate blocks can carry information jointly even when their individual parity biases vanish.

### A two-qubit example

Take $N=4$ and $k_1=k_2=1$. Each one-qubit state, averaged over either secret parity, is $I/2$. Its individual parity bias is therefore zero. Measure both qubits in $X$ and guess even when the outcomes agree, odd when they differ.

- For even secrets $s=0,2$, the two outcomes always agree.
- For odd secrets $s=1,3$, they agree with probability $1/2$.

With equal priors, the resulting success probability is $3/4$, matching the joint optimum. This demonstrates why a bound on each marginal is insufficient for arbitrary classical combination of outputs.

If outputs really were independent conditional on parity, total variation of product distributions would satisfy a telescoping bound, giving $\beta_{\rm joint}\le\sum_i\beta_i$. Polynomially many exponentially weak independent signals would then remain weak. The DCP parity-conditioned ensemble need not satisfy that independence assumption.

## 6. Postselection and formal scope

A single known support-$h$ relation gives the explicit construction with acceptance probability $2^{1-h}$ and total bias $2^{-h}$ when rejected runs are guessed randomly. This is an achievable bias; it need not equal the optimal bias for an arbitrary block containing additional relations. Equality holds in the isolated-pair examples given in the note.

The Lean source was rechecked successfully. It still contains 23 theorem declarations and has the same source hash. The [complete axiom audit](../formal/axiom_audit.log) records all 23 dependency lists and exit status 0. Every list contains only `propext`, `Classical.choice`, `Quot.sound`, or a subset. The new moment and probability proofs remain ordinary mathematical arguments outside the current formal core.

## 7. References and research status

The committed Markdown links contain no tracking parameters. The bibliography now explicitly distinguishes Regev's lattice connection from his polynomial-space dihedral algorithm, and includes Kuperberg's 2011 preprint [B4, B10, B11]. Regev's polynomial-space construction has time $2^{O(\sqrt{n\log n})}$; it should not be grouped without qualification with the $2^{O(\sqrt n)}$ time bound. Linear information-theoretic query sufficiency and the sample consumption of a sieve are also different resource statements [B2].

Impagliazzo–Naor provides relevant classical subset-sum density context [B12]. The most direct citation for quantum parity information is still Bacon–Childs–van Dam [B1]. All numbered references are in the [bibliography](bibliography.md).

The review's overall assessment remains appropriate: this is a technical study of a known problem. The expanded audit resolves the numerical concern within the checks performed and adds useful probability bounds. It does not provide an efficient measurement construction or a quantum computational advantage.
