# Parity information in dihedral phase states

Research note, 6 December 2026.

The [exact-moment appendix](parity_moments.md) and [expanded statistical audit](../experiments/PARITY_STATISTICAL_AUDIT.md) address the subsequent review of small-sample dispersion. A [plain-source version](https://raw.githubusercontent.com/florianocaprio/dihedral-coset-lab/main/docs/mathematical_note.md) is available if the rendered page does not load.

## Status and scope

This note gives self-contained finite-dimensional proofs and a reproducible experimental program. It separates information-theoretic distinguishability, explicit signed-relation search, and efficient implementation of a measurement. It does not claim a new efficient DCP algorithm or a separation from all classical algorithms.

The framework belongs to the established theory of dihedral hidden subgroup measurements. In particular, Bacon, Childs, and van Dam study optimal measurements, the least significant bit, and connections to average-case subset sum [B1, Sections 7–8]. We make no priority claim for the general parity/subset-sum connection. The purpose here is to state our model and arguments in a form that can be audited, implemented, and partially formalized. Numbered references appear in [bibliography.md](bibliography.md).

The original review was supplied as text. This note is a reconstruction of the mathematical claims at issue, not a claim to have audited an unavailable original manuscript line by line.

## 1. Input model and normalization

Fix $n\ge1$, $N=2^n$, and $q=N/2$. Let $s\in\mathbb Z_N$ be an unknown secret and let $k_1,\ldots,k_m\in\mathbb Z_N$ be known labels. A Fourier-sampled DCP phase qubit has the form

$$
|\phi_{k,s}\rangle=\frac{|0\rangle+\omega^{ks}|1\rangle}{\sqrt2},
\qquad \omega=e^{2\pi i/N}.
$$

For a fixed label vector, the product of $m$ such qubits is

$$
|\Phi_{\mathbf k,s}\rangle
=2^{-m/2}\sum_{x\in\{0,1\}^m}\omega^{s v(x)}|x\rangle,
\qquad v(x)=\sum_jk_jx_j\pmod N.
$$

The prior on $s$ is uniform. Conditional on even or odd parity, respectively, the density matrices are

$$
\rho_b(\mathbf k)=\frac2N\sum_{\substack{0\le s<N\\s\equiv b\pmod2}}
|\Phi_{\mathbf k,s}\rangle\langle\Phi_{\mathbf k,s}|,
\qquad b\in\{0,1\}.
$$

The labels are held fixed in Sections 2–4. Independence and uniformity of labels are used only for the probabilistic bounds. The measured task is recovery of one bit, $s\bmod2$, under this prior. It is not automatically equivalent to recovering the full secret in every resource model.

## 2. Exact parity kernel and signed relations

**Proposition 1.** For Boolean basis vectors $x,y$,

$$
(\rho_0-\rho_1)_{x,y}
=2^{1-m}\,\mathbf1\{v(x)-v(y)=q\pmod N\}.
\tag{1}
$$

**Proof.** Put $a=v(x)-v(y)$. Since $(-1)^s=\omega^{qs}$,

$$
\begin{aligned}
(\rho_0-\rho_1)_{x,y}
&=\frac{2^{1-m}}N\sum_{s=0}^{N-1}(-1)^s\omega^{sa}\\
&=\frac{2^{1-m}}N\sum_{s=0}^{N-1}\omega^{s(a+q)}.
\end{aligned}
$$

The finite character sum is $N$ when $a+q=0$ modulo $N$ and zero otherwise. Because $q=-q$ modulo $N$, this is exactly (1). The character identity follows from the finite geometric series when its ratio is not one, and from summing $N$ ones otherwise. ∎

**Corollary 1.** The following are equivalent:

1. $\rho_0(\mathbf k)\ne\rho_1(\mathbf k)$;
2. there are Boolean $x,y$ with $v(x)-v(y)=q$;
3. there exists $\delta\in\{-1,0,1\}^m$ with $\sum_j\delta_jk_j=q\pmod N$.

**Proof.** The scalar $2^{1-m}$ in (1) is nonzero, proving the equivalence of the first two statements. A pair $x,y$ gives $\delta=x-y$. Conversely, for a given $\delta$, choose $(x_j,y_j)=(1,0)$ when $\delta_j=1$, $(0,1)$ when $\delta_j=-1$, and $(0,0)$ when $\delta_j=0$. ∎

This is an existence theorem. It does not provide an efficient procedure for extracting $\delta$ from a circuit description, or require that a classical circuit compiler explicitly compute such a witness. Establishing either assertion would need another theorem.

The Lean project formalizes the finite-character argument and the equivalence with a signed Boolean witness. See the separate formalization inventory for its exact definitions and theorem names.

## 3. Exact amount of parity information

For $0\le u<q$, define disjoint fibers

$$
A_u=\{x:v(x)=u\},\qquad B_u=\{x:v(x)=u+q\},
$$

with sizes $a_u,b_u$. Let $|A_u\rangle=\sum_{x\in A_u}|x\rangle$, and similarly for $B_u$. These vectors are unnormalized. Equation (1) becomes

$$
\Delta:=\rho_0-\rho_1
=2^{1-m}\sum_{u=0}^{q-1}
\bigl(|A_u\rangle\langle B_u|+|B_u\rangle\langle A_u|\bigr).
\tag{2}
$$

If $a_u b_u>0$, restrict to the orthonormal basis $|A_u\rangle/\sqrt{a_u}$, $|B_u\rangle/\sqrt{b_u}$. The corresponding block is

$$
2^{1-m}\begin{pmatrix}0&\sqrt{a_ub_u}\\\sqrt{a_ub_u}&0\end{pmatrix}.
$$

Its eigenvalues are $\pm2^{1-m}\sqrt{a_ub_u}$. All fiber-orthogonal directions have eigenvalue zero, and blocks for different $u$ are mutually orthogonal. Therefore

$$
\|\Delta\|_1=2^{2-m}\sum_{u=0}^{q-1}\sqrt{a_ub_u}.
\tag{3}
$$

For equal priors, a two-outcome effect $0\le E\le I$ has success probability

$$
\frac12\operatorname{tr}(E\rho_0)+\frac12\operatorname{tr}((I-E)\rho_1)
=\frac12+\frac12\operatorname{tr}(E\Delta).
$$

Diagonalizing the Hermitian matrix $\Delta$, this expression is maximized by taking $E$ equal to the projector on its positive eigenspace. Since $\operatorname{tr}\Delta=0$, the sum of its positive eigenvalues is $\|\Delta\|_1/2$. This proves the equal-prior Helstrom formula directly in the present finite-dimensional setting.

**Proposition 2.** The optimal success probability and bias are

$$
\boxed{P_{\rm opt}(\mathbf k)=\frac12+\beta(\mathbf k),\qquad
\beta(\mathbf k)=2^{-m}\sum_{u=0}^{q-1}\sqrt{a_ub_u}.}
\tag{4}
$$

In particular, $0\le\beta\le1/2$, because $\sqrt{a_ub_u}\le(a_u+b_u)/2$ and $\sum_u(a_u+b_u)=2^m$. A relation exists exactly when $\beta>0$. This does not imply $\beta\ge1/\mathrm{poly}(n)$.

Equation (4) characterizes a measurement mathematically. Constructing it may require operations on large subset-sum fibers; the formula itself is not a polynomial-time implementation.

### A small exact example

Take $N=64$ and $\mathbf k=(1,2,4,8,17)$. The Boolean subset sums are exactly

$$
\{0,\ldots,15\}\cup\{17,\ldots,32\},
$$

each with multiplicity one. The only occupied antipodal pair is $(0,32)$. Thus

$$
\beta=\frac1{32},\qquad P_{\rm opt}=\frac{17}{32}=0.53125.
$$

The relation $1+2+4+8+17=32$ has minimum support 5: every proper subset of these positive labels has total smaller than 32, so a signed sum supported on it has absolute value smaller than 32. It cannot be congruent to 32 modulo 64.

### An exponentially weak family

For $2\le h\le n-1$, take $k_j=2^{j-1}$ for $j=1,\ldots,h-1$ and the last label to be $q-(2^{h-1}-1)$. Their sum is $q$. The two intervals of Boolean subset sums are disjoint, each sum is unique, and the only antipodal pair is $(0,q)$. Hence the minimum support is $h$ but $\beta=2^{-h}$. This establishes the gap between existence and a useful signal for a growing family, not only a fixed toy example.

## 4. What one known relation actually buys

Suppose a relation $\delta$ of support $h$ is already known. Restrict to those $h$ phase qubits and choose complementary Boolean strings $x,y$ with $x-y=\delta$ on the support. Project the state onto $\operatorname{span}\{|x\rangle,|y\rangle\}$. Since all Boolean amplitudes have equal magnitude, the probability of acceptance is

$$
p_{\rm acc}=2^{1-h}.
$$

Upon acceptance, the normalized state, up to a global phase, is

$$
\frac{|x\rangle+(-1)^s|y\rangle}{\sqrt2}.
$$

An affine reversible bit transformation maps the two strings to $0^h$ and $10^{h-1}$, after which an $X$ measurement on the first qubit reads the parity exactly. This uses polynomially many elementary gates given $x,y$.

If rejected runs are assigned a fair random guess, the total success probability is $1/2+2^{-h}$. The large conditional success probability therefore does not remove the acceptance cost. In the DCP sampling model, the consumed unknown states cannot simply be cloned, and regenerating the same chosen labels must not be assumed free.

This is one measurement using one witness. It need not be optimal when many antipodal fiber pairs are present. Equation (4) describes their total possible contribution.

## 5. Random-label relation bound

Assume now that $k_1,\ldots,k_m$ are independent and uniform in $\mathbb Z_N$. Let $r_{\min}$ be the minimum support of a relation, and put $r_{\min}=\infty$ when none exists.

For every fixed nonzero $\delta\in\{-1,0,1\}^m$, at least one coefficient is $+1$ or $-1$. Conditioning on all other labels, its signed sum is uniform in $\mathbb Z_N$. Therefore

$$
\Pr[\delta\cdot\mathbf k=q]=1/N.
$$

There are $\binom mj2^j$ integer sign vectors of support $j$. The vectors $\delta$ and $-\delta$ define the same event, since $q=-q$; they are distinct as integer sign vectors. Taking one representative from each pair and using the union bound gives

$$
\boxed{\Pr[r_{\min}\le r]
\le\min\left(1,\frac1N\sum_{j=1}^{\min(r,m)}\binom mj2^{j-1}\right).}
\tag{5}
$$

No independence between the relation events is asserted or needed. For $N=2$, additional coincidences between events are harmless; the displayed inequality remains valid.

### A stronger bound that accounts for signal strength

Let $J=J(\mathbf k)$ be any label-dependent choice of at most $r\le m$ phase qubits, and let $\beta_J$ be their optimal parity bias. All labels may be known to the measurement designer. The choice of $J$ may not depend on prior quantum outcomes carrying information about $s$.

**Proposition 3.** Under independent uniform labels,

$$
\boxed{\mathbb E_{\mathbf k}\beta_J(\mathbf k)
\le\min\left(\frac12,\frac1{2N}\sum_{j=1}^{r}\binom mj\right).}
\tag{5a}
$$

**Proof.** Fix the labels and the chosen block, and write $R=|J|$. Because $a_ub_u$ is a nonnegative integer, $\sqrt{a_ub_u}\le a_ub_u$, whence $\beta_J\le2^{-R}\sum_u a_ub_u$.

The number of ordered Boolean pairs satisfying $v(x)-v(y)=q$ is $2\sum_u a_ub_u$. A fixed signed relation of support $h$ is the difference of exactly $2^{R-h}$ ordered pairs: each zero coordinate permits either $(0,0)$ or $(1,1)$, while the other coordinates are fixed. Grouping a relation with its negative therefore gives

$$
\beta_J\le
\sum_{\substack{\delta\ {\rm modulo}\ \pm\\\operatorname{supp}\delta\subseteq J}}
2^{-\|\delta\|_0}\,\mathbf1\{\delta\cdot\mathbf k=q\}.
$$

Enlarge the sum to all nonzero global sign vectors of support at most $r$. This inequality is pointwise for every label vector, so it remains valid when $J$ depends on those labels. Each support-$j$ relation has probability $1/N$, and there are $\binom mj2^{j-1}$ choices modulo sign. Taking expectations gives

$$
\mathbb E\beta_J\le\frac1N\sum_{j=1}^{r}\binom mj2^{j-1}2^{-j}
=\frac1{2N}\sum_{j=1}^{r}\binom mj.
$$

Finally use $\beta_J\le1/2$. ∎

Unlike a bound that grants bias $1/2$ whenever any relation exists, (5a) accounts for the limited weight of individual relations. It is an upper bound, not a decomposition of the bias into independent usable witnesses.

For all $m$ qubits, without restricting the measurement at all, it gives

$$
\mathbb E\beta_{\rm full}\le\min\left(\frac12,\frac{2^m-1}{2N}\right).
\tag{5b}
$$

Thus if $m\le(1-\varepsilon)n$, the average parity bias is less than $2^{-\varepsilon n-1}$ even for an arbitrarily complex collective measurement. This is consistent with the established information threshold for dihedral measurements [B1]; we do not claim a new general threshold theorem.

For the special case $m=n$, (5a) equals $\tfrac12\Pr[1\le B\le r]$ with $B\sim\mathrm{Bin}(n,1/2)$. The binomial lower-tail estimate $\Pr[B\le n/2-t]\le e^{-2t^2/n}$ implies that an inverse-polynomial average bias requires

$$
r\ge n/2-O(\sqrt{n\log n}).
\tag{5c}
$$

For a fixed positive average bias, the corresponding necessary condition is $r\ge n/2-O(\sqrt n)$. The existence of a much shorter relation does not contradict either statement: its signal can be too weak.

## 6. A restricted shallow-circuit lower bound

The model must be stated before applying a causal-cone argument. We assume:

- $m$ input phase qubits with independent uniform labels;
- ancillas independent of the secret and initially independent of the phase-register system;
- a depth-$d$ unitary circuit built from one- and two-qubit gates;
- a final measurement of one designated output qubit as the parity decision;
- arbitrary dependence of the circuit and designated output on all classical labels, but no dependence on the unknown secret.

In this statement there are no intermediate measurements with unrestricted feedforward, and no global classical decoding of many final measurement outcomes. These are different models, not prohibited research directions.

The backward cone of one output contains at most $2^d$ input wires: moving backward through each disjoint two-qubit gate layer can at most double the number. Thus it meets a subset $J$ of at most

$$
r=\min(m,2^d)
$$

phase qubits. The output distribution depends on the phase input only through that subsystem. If no relation supported on $J$ exists, Corollary 1 shows that the two parity ensembles have the same reduced state. They remain indistinguishable after the circuit and measurement.

Even if the circuit chooses $J$ after seeing all labels, failure of every relation of support at most $r$ rules out information in every possible such cone. Therefore (5) covers label-dependent selection without assuming independence of the selected labels.

On the event that some suitable relation exists, the bias cannot exceed $1/2$. Averaging over labels and the uniform secret proves

$$
P_{\rm succ}-\frac12
\le\frac12\min\left(1,\frac1N\sum_{j=1}^{r}\binom mj2^{j-1}\right).
\tag{6}
$$

Applying Proposition 3 to the label-selected cone gives the stronger bound

$$
P_{\rm succ}-\frac12
\le\min\left(\frac12,\frac1{2N}\sum_{j=1}^{\min(m,2^d)}\binom mj\right).
\tag{6a}
$$

The weaker existence bound is retained because it is exactly the event measured by the minimum-support experiment. Neither argument covers selection based on secret-dependent intermediate measurement outcomes.

### Consequence for depth

For $1\le r\le m$,

$$
\sum_{j=1}^{r}\binom mj2^{j-1}
\le\frac r2\left(\frac{2em}{r}\right)^r.
$$

Here $\binom mj\le(em/j)^j$, and $j\mapsto j\log(2em/j)$ increases on $[1,m]$. If $m\le n^C$ for fixed $C$ and the desired average bias is at least $n^{-a}$ for fixed $a$, (6) requires

$$
r\log_2(2em/r)\ge n-O(\log n).
$$

Consequently $r=\Omega(n/\log n)$, and

$$
d\ge\log_2n-\log_2\log n-O(1).
\tag{7}
$$

For $m=\Theta(n)$, the condition strengthens to $r=\Omega(n)$, because $r\log(m/r)=o(n)$ when $r=o(n)$. Then $d\ge\log_2n-O(1)$.

These are necessary conditions within the stated model. They do not prove that the lower bound is attainable, that all shallow hybrid algorithms fail, or that a logarithmic-depth implementation exists. Measuring many individual qubits and decoding all their outcomes classically is outside this single-output argument.

The restriction on a selected cone is meaningful even when the total sample count exceeds the information threshold. For example, $n=64$, $m=128$, and $d=2$ give $r=4$ and the mean-bias bound

$$
\frac{\sum_{j=1}^{4}\binom{128}{j}}{2\cdot2^{64}}
=\frac{11{,}017{,}632}{2^{65}}
\approx2.98633514\times10^{-13}.
$$

This example has $m>n$, so the global low-sample information barrier alone does not explain the restricted-output bound. No claim is made here that the bound is a new result in the literature.

## 7. A measure-first X/Y baseline

Fix a failure target $0<\eta<1$ and a positive integer number of samples $M$. For each independent phase sample with uniform label $k$, choose the $X$ or $Y$ basis with probability $1/2$ and record the outcome $z\in\{-1,+1\}$ together with both the label and the basis. Define $W=2z$ for $X$ and $W=2iz$ for $Y$. With $\phi=2\pi ks/N$,

$$
\mathbb E[z\mid k,X]=\cos\phi,\quad
\mathbb E[z\mid k,Y]=\sin\phi,\quad
\mathbb E[W\mid k]=e^{i\phi}.
$$

For each candidate $t\in\mathbb Z_N$, use

$$
C_M(t)=\frac1M\sum_{j=1}^MW_je^{-2\pi i k_jt/N}.
$$

Character orthogonality gives $\mathbb E C_M(t)=\mathbf1\{t=s\}$. Every real summand lies in $[-2,2]$. Applying the standard bounded-variable Hoeffding inequality with deviation $1/3$, followed by a union bound over the $N$ candidates, yields

$$
\Pr\left[\exists t:\left|\Re C_M(t)-\mathbf1\{t=s\}\right|\ge\frac13\right]
\le2N\exp(-M/72).
$$

Therefore

$$
M\ge72\ln(2N/\eta)
$$

is sufficient for the largest real score to identify $s$ with failure probability at most $\eta$. On the good event the true score exceeds $2/3$ and every false score is below $1/3$.

This establishes polynomial **sample** complexity in $n$ and $\log(1/\eta)$, not polynomial computational complexity. Evaluating all scores directly takes $O(MN)$ operations; binning samples by label followed by an FFT takes $O(M+N\log N)$ time and $O(N)$ storage, still exponential in $n$.

The general distinction between few queries and expensive classical postprocessing is already present in Ettinger–Høyer [B2]. The displayed X/Y scoring proof is included to fix constants and conventions. The two committed experiments study relations and optimal parity bias; they do not supply a new X/Y success-frequency dataset.

After measurement the original phase coherence is unavailable, but it does not follow that the hybrid algorithm cannot improve. A faster classical decoder for these records would improve its total cost; a later quantum algorithm acting on the records is also logically possible. Neither possibility is established here. Keeping only X data introduces the additional ambiguity $s\leftrightarrow-s$, since cosine is even.

## 8. Discarding labels

For one phase qubit, if the full label is independently averaged out,

$$
\frac1N\sum_k|\phi_{k,s}\rangle\langle\phi_{k,s}|
=\frac12\begin{pmatrix}
1&N^{-1}\sum_k\omega^{-ks}\\
N^{-1}\sum_k\omega^{ks}&1
\end{pmatrix}.
$$

For $s\ne0\pmod N$, the two off-diagonal sums vanish and the state is $I/2$. For $s=0$ the state is $|+\rangle\langle+|$, so the exception must be retained. This calculation concerns complete loss of the label. It is not itself a theorem about partial label compression.

The information-loss barrier of Gupte–Ragavan–Zhandry [B6] concerns a specified Fourier-sampling/subset-sum-measurement template and specified label-retention rules. It should not be turned into a no-go theorem for every DCP algorithm.

## 9. Experimental specification

### Minimum-support experiment

The labels are split into two halves. Enumerate every ternary assignment in each half, and retain a minimum-weight assignment for each modular residue. For every right-half residue, find the complementary left-half residue and minimize the sum of their weights. This is exact: replacing a half-assignment by a lighter assignment with the same residue preserves every possible partner and cannot increase the cost.

The recorded grid uses $n\in\{8,12,16,20,24\}$, $m\in\{12,16,20,22\}$, and 100 instances per setting. The solver is checked against independent exhaustive enumeration on small cases and reconstructs witnesses. A `no_relation` status is an exhaustive conclusion, not a timeout. The source and raw data are in [experiments](../experiments/README.md).

The time and storage are exponential in half the label count; sorting adds overhead. Labels are sampled randomly, so no conclusion about adversarial worst-case ILP follows.

### Parity-information experiment

Compute exact subset-sum multiplicities by the recurrence

$$
c_0[0]=1,\qquad c_{j+1}[u]=c_j[u]+c_j[u-k_{j+1}],
$$

with all indices modulo $N$. Evaluate (4) from these counts. The recorded counts fit in signed 64-bit integers. Square roots and the final sum are evaluated in `float64`; the reported decimal bias is not a formal exact-real certificate.

The grid uses $n\in\{8,12,16\}$, $m\in\{8,12,16,20,24\}$, and 20 instances per setting. Small cases are checked independently by building the two density matrices and computing the eigenvalues of their difference. The analytic $N=64$ example is another check. For $m=24$, minimum support is deliberately marked `not_computed`, not `no_relation`.

The DP costs $O(m2^n)$ time and $O(2^n)$ memory. It computes the information-theoretic optimum and does not synthesize an efficient measurement circuit. Finite-sample histograms and medians are descriptive observations; they do not establish an asymptotic threshold or a tight depth lower bound.

## 10. Formalization boundary and next mathematical question

The Lean core proves finite character identities, the normalized parity-kernel formula, and its equivalence with an existential signed witness. It does not certify trace norms, quantum circuit semantics, the causal-cone combinatorics, probability bounds, or Python execution. Those claims have separate arguments and checks in this repository. Ordinary Lean logical axioms are distinguished from an unproved project-specific assumption; the audit records the actual dependencies.

The research question is now more specific: can one design a uniformly constructible measurement that captures an inverse-polynomial or constant fraction of the available bias with a justified resource budget? It may aggregate many relations or act on subset-sum fibers. A proposed compiler must include its own cost; a postselected construction must include its acceptance probability.

A result about arbitrary 0–1 ILP would additionally require a separately proved reduction into the exact DCP input distribution and sample model. The relation between DCP and subset sum does not by itself supply that reverse reduction.

## 11. Statistical refinement after the second review

Define the normalized antipodal pair count

$$
Z=2^{-m}\sum_{u=0}^{N/2-1}c[u]c[u+N/2],
\qquad \beta\le Z.
$$

The [moment appendix](parity_moments.md) proves

$$
\mathbb EZ=\frac{2^m-1}{2N},
$$

$$
\operatorname{Var}Z
=\frac{(3/2)^m-1}{2N}
+\frac{(2^m-1)/4-((3/2)^m-1)}{N^2}.
$$

It also bounds the mean loss from multiple assignments in the same fiber. With $M=2^m$ and $\kappa=1-1/\sqrt2$,

$$
\max\left\{0,\frac{M-1}{2N}-\kappa\frac{(M-1)(M-2)}{N^2}\right\}
\le\mathbb E\beta\le\min\left\{\frac12,\frac{M-1}{2N}\right\}.
$$

For $n=16,m=12$, this places the population mean between $0.0300990943073\ldots$ and $0.03124237060546875$. The independent 20,000-instance audit found mean $0.0302270378395\ldots$. Its original 20-instance predecessor was a high sample and is retained without alteration. The audit reports mean, median, standard deviation, confidence bounds, and empirical reference frequencies for groups of 20.

The appendix supplies explicit Markov, Bernstein, and second-moment arguments, with their different meanings stated separately. In particular, an exponentially small expectation already yields a high-probability exclusion by Markov. None of these refinements supplies an efficient implementation of the optimal measurement, and the new moment arguments are not part of the current Lean core.
