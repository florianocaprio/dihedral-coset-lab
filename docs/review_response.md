# Response to the review and research status

6 December 2026.

**Historical response based on the exploratory datasets.** The 20-case table below is retained for provenance. For $n=16,m=12$, use the subsequent [20,000-case audit](../experiments/PARITY_STATISTICAL_AUDIT.md): median optimal success 52.24609375%, mean optimal success 53.02270378%, and 420 zero-bias cases (2.1%). The convention is $\beta=P_{\rm opt}-1/2$.

The review correctly identifies the role of modular relations and the importance of accounting for classical control. We must, however, distinguish what follows from the calculations from what would require an additional theorem. The accompanying mathematical note explicitly reconstructs the assumptions and proofs.

## 1. The main correction: existence does not imply classical extraction

For a block of phase qubits with known labels, we have proved:

$$
\text{the two parities are distinguishable}
\iff
\exists\delta\in\{-1,0,1\}^m:
\sum_j\delta_jk_j=N/2\pmod N.
$$

This does not prove that every label-dependent circuit must have a classical compiler that explicitly finds such a vector. A circuit could exploit several relations collectively. Ruling this out would require a reduction that transforms the circuit or its compiler into an extraction algorithm, together with bounds on its cost and success probability.

The work of Bacon–Childs–van Dam establishes connections between certain implementations of optimal measurements and quantum sampling from Subset Sum solutions. The restrictions on the implementation and the quantum nature of the resulting algorithm are essential. That reference does not justify the broader conclusion about the classical control of an arbitrary circuit. Moreover, our random-label distribution and specific target are not automatically interchangeable with the worst case of an NP-complete problem.

## 2. The second correction: a relation may provide very little signal

Let $c[u]$ denote the number of binary assignments whose sum equals $u$ modulo $N$. We derived the exact formula

$$
P_{\rm opt}=\frac12+\beta,\qquad
\beta=2^{-m}\sum_{u=0}^{N/2-1}\sqrt{c[u]c[u+N/2]}.
$$

The proof decomposes the difference between the two density matrices into blocks associated with pairs of residues separated by $N/2$, then computes their eigenvalues. The note presents every step. This is an information-theoretic characterization; it does not construct an efficient circuit.

For $N=64$ and $\mathbf k=(1,2,4,8,17)$, an obvious relation exists because the sum is 32. Yet the optimal success probability is only $17/32$, or **53.125%**. The note also gives a growing family with bias $2^{-h}$, exponentially small in the support size $h$.

A single known witness enables a measurement that reads the parity perfectly whenever it accepts, but its acceptance probability is $2^{1-h}$. Ignoring this cost would turn a correct postselection result into a false speedup.

## 3. Completed experiments

The first program finds the exact minimum support using meet-in-the-middle. It solved **2,000 instances** with parameters up to $n=24$ and $m=22$. The results contain **1,792 witnesses** and **208 instances with no relation**; the latter are exhaustive conclusions, not timeouts. The solver is checked against independent enumeration on 100 small cases and six fixed examples.

The second program computes binary subset-sum counts and the optimal bias on **300 instances**. Eighteen small cases are checked against density matrices constructed directly, and an additional check uses the analytic example.

For $n=16$, with 20 trials per row:

| Number of labels | Median optimal success probability | Interpretation |
| ---: | ---: | --- |
| 8 | 50.0000% | No parity information in these trials |
| 12 | 53.3213% | All 20 pilot cases had a relation; 420/20,000 expanded-audit cases did not |
| 16 | 80.6236% | Substantial information about parity |
| 20 | 99.3348% | Nearly perfect optimal measurement |
| 24 | 99.9646% | Nearly perfect optimal measurement |

The counts are computed exactly using integers; square roots are evaluated in floating point. The dynamic program costs $O(m2^n)$ and does not implement the measurement. The medians describe these samples, not a guarantee for every instance or an asymptotic theorem.

## 4. The shallow-circuit bound remains valid within its model

A single output of a depth-$d$ unitary circuit with two-qubit gates depends on at most $2^d$ input qubits. If that subset contains no relation, it carries no information about parity.

The union bound over all short relations also covers a cone selected as a function of the labels. The constant can be improved by counting $\delta$ and $-\delta$ together: for the target $N/2$, they describe the same event.

With a polynomial number of labels, this yields the necessary condition $d\ge\log_2n-\log_2\log n-O(1)$ for an inverse-polynomial average bias. When $m=\Theta(n)$, it strengthens to $d\ge\log_2n-O(1)$.

The theorem does not cover intermediate measurements with general feedforward or joint classical decoding of many outputs. The word “adaptive” therefore needs qualification: choosing the circuit from the labels is covered; an adaptive protocol based on quantum outcomes requires a different model.

We also derived a stronger upper bound that accounts for signal strength. For a block of at most $r$ qubits selected using all the labels, the average bias satisfies

$$
\mathbb E\beta_J\le\min\left(\frac12,\frac1{2N}\sum_{j=1}^{r}\binom mj\right).
$$

The proof counts relations with a weight $2^{-j}$ for each one, justified by the bias formula; it does not assume independence between events. For all $m$ qubits, it follows that $\mathbb E\beta\le(2^m-1)/(2N)$. Thus, below a fixed fraction of $n$ samples, the average signal is exponentially small even when an arbitrary collective measurement is allowed. This agrees with the threshold already known in the literature; we make no novelty claim for this observation.

## 5. X/Y: few samples, expensive decoding

The bound $M\ge72\ln(2N/\eta)$ is confirmed by the concentration proof in the note. Exhaustive decoding remains exponential in $n=\log_2N$. This is the unresolved computational cost.

The protocol must record both the X/Y basis and the outcome. Describing the data only as bits with a cosine bias omits the role of the sine component and the ambiguity between $s$ and $-s$. After measurement, the original coherence is lost, but a better classical decoder would still improve the hybrid algorithm. It has therefore not been proved that every improvement must necessarily occur before measurement.

## 6. Lean: what it adds and what it does not certify

The correct name is **Lean 4**. We prepared a compilable project with pinned versions and an inventory of the checked propositions. It formalizes the core finite character sums, the difference between the parity kernels, and the equivalence with the existence of a witness with coefficients $-1,0,1$.

The file does not formalize the complete quantum-circuit model, the trace-norm calculation, Hoeffding's inequality, the union bound, or Python execution. Those elements are proved or checked separately. It would be incorrect to write “Lean certified the entire article.”

A complete, auditable conventional mathematical proof is sufficient as the foundation for an article. Lean adds verification of the formalized parts; it does not establish the novelty of a result, the correctness of its physical interpretation, or a complexity bound that does not appear in the theorem.

## 7. References and the next research direction

The arXiv version history for Brakerski–Kirshanova–Stehlé–Wen confirms the version dated **26 November 2026**. For Cao–Eisert, the PRL publication on **23 February 2026** and the arXiv revision in March 2026 are distinct events: one date does not contradict the other. The [bibliography](bibliography.md) contains the primary-source links.

The useful next question is: **can we implement a measurement that captures a significant fraction of the available bias while accounting for every required resource?** Merely finding a short relation does not answer this question. The project now provides a metric, verifiable examples, and a formal foundation for assessing a concrete proposal. Quantum advantage and a reduction from general 0–1 ILP remain goals to be proved, not results of this repository.
