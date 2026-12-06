# Exact moments and probability bounds for parity information

6 December 2026.

This appendix supplements the [mathematical note](mathematical_note.md). It derives exact moments of a combinatorial upper bound on the parity bias, a lower bound on the expected bias, and probability bounds that distinguish upper-tail exclusion from positive-probability lower bounds. No claim of novelty relative to the optimal-dihedral-measurement literature is made. These moment and probability results are ordinary mathematical proofs; they are not currently included in the Lean formal core.

## 1. Definitions

Let $N=2^n$ with $n\ge1$, let $q=N/2$, and let $m\ge1$. The labels $k_1,\ldots,k_m$ are independent and uniform in $\mathbb Z_N$. Put $M=2^m$. For a Boolean vector $x$, define

$$
v(x)=\sum_{i=1}^{m}k_ix_i\pmod N,
\qquad
c_u=\#\{x\in\{0,1\}^m:v(x)=u\}.
$$

The secret is uniform and independent of the labels. For these fixed labels, the optimal bias in identifying its parity is

$$
\beta(\mathbf k)=M^{-1}\sum_{u=0}^{q-1}\sqrt{c_uc_{u+q}}.
\tag{1}
$$

Define the number of occupied antipodal fiber pairs and the number of antipodal Boolean pairs, respectively, by

$$
R(\mathbf k)=\sum_{u=0}^{q-1}\mathbf1\{c_uc_{u+q}>0\},
\qquad
T(\mathbf k)=\sum_{u=0}^{q-1}c_uc_{u+q}.
$$

The normalized pair count is

$$
Z(\mathbf k)=M^{-1}T(\mathbf k).
\tag{2}
$$

Because $c_uc_{u+q}$ is a nonnegative integer,

$$
\boxed{M^{-1}R\le\beta\le Z.}
\tag{3}
$$

Also $0\le\beta\le1/2$. In contrast, $Z$ is not necessarily at most $1/2$: multiple Boolean assignments can belong to the same fiber. Bounds involving $Z$ must not treat it as a probability.

## 2. A signed-relation representation of the pair count

For every nonzero integer vector $\delta\in\{-1,0,1\}^m$, write $h(\delta)$ for its support size and define

$$
I_\delta(\mathbf k)=\mathbf1\{\delta\cdot\mathbf k=q\pmod N\}.
$$

Since $q=-q$ modulo $N$, $I_\delta=I_{-\delta}$. Choose one representative of each pair $\{\delta,-\delta\}$; for example, require its first nonzero coordinate to be $+1$. The representatives are integer sign vectors, including when $N=2$.

A fixed signed vector with support $h$ is the difference of exactly $2^{m-h}$ ordered Boolean pairs $(x,y)$: the nonzero coordinates determine $(x_i,y_i)$, and each zero coordinate permits either $(0,0)$ or $(1,1)$. Every antipodal Boolean pair has two orientations. Grouping a signed vector with its negative therefore gives

$$
\boxed{Z=\sum_{\delta\ {\rm modulo}\ \pm}2^{-h(\delta)}I_\delta.}
\tag{4}
$$

In particular, one relation of support $h$ produces $2^{m-h}$ antipodal Boolean pairs. These pair events occur together. Treating all antipodal Boolean-pair indicators as independent loses this dependence.

## 3. Exact relation covariances

Write $p=1/N$. Every nonzero sign vector contains a coefficient $+1$ or $-1$. Conditional on the remaining labels, its signed sum is uniform, so

$$
\mathbb E I_\delta=p.
\tag{5}
$$

### Different supports

Suppose $\delta$ and $\varepsilon$ have distinct nonempty supports. After interchanging them if necessary, choose a coordinate $a$ in $\operatorname{supp}\delta\setminus\operatorname{supp}\varepsilon$, and choose $b\in\operatorname{supp}\varepsilon$. The coefficient matrix on these two coordinates is

$$
\begin{pmatrix}\delta_a&\delta_b\\0&\varepsilon_b\end{pmatrix},
$$

whose determinant is $\pm1$. It is invertible modulo $N$. After conditioning on all other labels, the two signed sums are therefore jointly uniform on $\mathbb Z_N^2$. Consequently,

$$
\mathbb E[I_\delta I_\varepsilon]=p^2,
\qquad
\operatorname{Cov}(I_\delta,I_\varepsilon)=0.
\tag{6}
$$

This is pairwise independence, not a claim that the full family of relation events is mutually independent.

### The same support, distinct representatives

Suppose instead that the support is the same, but the representatives are distinct modulo sign. Split the support into nonempty sets $A$ and $B$ where the signs agree and disagree. Set

$$
U=\sum_{i\in A}\delta_i k_i,
\qquad
V=\sum_{i\in B}\delta_i k_i.
$$

The sums $U,V$ are independent and uniform. The two relation equations become

$$
U+V=q,\qquad U-V=q\pmod N.
$$

There are exactly two solutions for $(U,V)$: $(0,q)$ and $(q,0)$. Hence

$$
\mathbb E[I_\delta I_\varepsilon]=2p^2,
\qquad
\operatorname{Cov}(I_\delta,I_\varepsilon)=p^2.
\tag{7}
$$

For $N=2$, different sign representatives on the same support describe the same event. Formula (7) remains correct because $2/N^2=1/N$ in that case.

Finally, an indicator paired with itself has variance $p(1-p)$.

## 4. Exact mean and variance of $Z$

A support of size $j$ has $L_j=2^{j-1}$ sign representatives. Its contribution to (4) has mean $2^{-j}L_jp=p/2$. Summing over supports gives

$$
\boxed{\mu:=\mathbb EZ=\frac{2^m-1}{2N}.}
\tag{8}
$$

For one fixed support, its variance is

$$
\begin{aligned}
2^{-2j}\left[L_jp(1-p)+L_j(L_j-1)p^2\right]
&=2^{-j-1}p+\left(\frac14-2^{-j}\right)p^2.
\end{aligned}
$$

Distinct supports have zero covariance by (6). Since

$$
\sum_{j=1}^{m}\binom mj2^{-j}=(3/2)^m-1,
$$

we obtain the exact formula

$$
\boxed{
\operatorname{Var}Z
=\frac{(3/2)^m-1}{2N}
+\frac{(2^m-1)/4-((3/2)^m-1)}{N^2}.
}
\tag{9}
$$

Thus $\mathbb EZ^2=\mu^2+\operatorname{Var}Z$ is also known exactly. Equation (9) is a variance identity for $Z$, not for $\beta$. A pointwise inequality $\beta\le Z$ does not imply $\operatorname{Var}\beta\le\operatorname{Var}Z$.

### The case $n=16$, $m=12$

Here $N=65536$ and $M=4096$. The exact values are

$$
\mu=\frac{4095}{131072}=0.03124237060546875,
$$

$$
\operatorname{Var}Z
=\frac{17283706895}{17592186044416}
\approx0.0009824649904999205,
$$

and

$$
\operatorname{SD}(Z)\approx0.03134429757547488.
$$

If the antipodal Boolean pairs were modeled as independent rare events with a Poisson count of the same mean, the normalized standard deviation would instead be about $0.00276179866864$, more than eleven times smaller. The exact variance shows that this independent-pair approximation is unsuitable for $Z$.

This comparison does not, by itself, determine the standard deviation of $\beta$ or of a sample median. Those require their own calculation or experiment. In particular, an upper bound on a population expectation cannot be used as a deterministic upper bound on the median of twenty observations.

## 5. A lower bound on the expected bias

The occupied-fiber inequality in (3) is a useful deterministic bound. A different argument yields an explicit lower bound on $\mathbb E\beta$ without needing the distribution of $R$.

Let

$$
\kappa=1-\frac1{\sqrt2}.
$$

For all nonnegative integers $a,b$,

$$
0\le ab-\sqrt{ab}\le\kappa\,ab(a+b-2).
\tag{10}
$$

**Proof.** If $ab=0$, both sides are zero. If $a=b=1$, the difference is zero. If $a+b=3$, then $ab=2$ and the upper bound is an equality. For $a+b\ge4$, the arithmetic-geometric mean inequality gives

$$
1-\frac1{\sqrt{ab}}
\le1-\frac2{a+b}
=\frac{a+b-2}{a+b}
\le\frac{a+b-2}{4}
\le\kappa(a+b-2).
$$

Multiplying by $ab$ proves (10). ∎

Applying this inequality to antipodal fibers gives

$$
Z-\beta
\le\frac\kappa M\sum_{u=0}^{q-1}
c_uc_{u+q}(c_u+c_{u+q}-2).
\tag{11}
$$

The sum on the right counts ordered triples of distinct Boolean vectors $(x,z,y)$ such that

$$
v(z)=v(x),\qquad v(y)=v(x)+q\pmod N.
$$

For each fixed triple, the two coefficient vectors $z-x$ and $y-x$ have distinct nonempty supports. To see the distinction, note that for a fixed Boolean $x$, the support of $z-x$ determines $z$ uniquely; the two supports could coincide only if $y=z$. The same unit-minor argument as in Section 3 therefore proves that these two equations hold with probability exactly $1/N^2$.

There are $M(M-1)(M-2)$ ordered triples of distinct Boolean vectors. Taking expectations in (11) gives

$$
\mathbb E(Z-\beta)
\le\kappa\frac{(M-1)(M-2)}{N^2}.
$$

Define

$$
L=\max\left\{0,\frac{M-1}{2N}
-\kappa\frac{(M-1)(M-2)}{N^2}\right\}.
$$

Then

$$
\boxed{L\le\mathbb E\beta\le\min\{1/2,\mu\}.}
\tag{12}
$$

For $n=16,m=12$, this provides the rigorous interval

$$
\boxed{0.030099094307310365\ldots
\le\mathbb E\beta
\le0.03124237060546875.}
\tag{13}
$$

These are bounds on the population mean, not on individual trials or sample medians. The displayed decimal lower endpoint approximates its exact expression involving $\sqrt2$.

## 6. Consequences for second moments and sampling uncertainty

The pointwise inequality $0\le\beta\le Z$ implies

$$
\mathbb E\beta^2\le\mathbb EZ^2=\mu^2+\operatorname{Var}Z.
$$

Combining it with $\mathbb E\beta\ge L$ yields

$$
\operatorname{Var}\beta
\le V_*:=\min\left\{\frac1{16},\;
\mu^2+\operatorname{Var}Z-L^2\right\}.
\tag{14}
$$

The bound $1/16$ follows from $0\le\beta\le B=1/2$: since $\beta^2\le B\beta$, its variance is at most $B\mathbb E\beta-(\mathbb E\beta)^2\le B^2/4$. At $n=16,m=12$, the second term in (14) is approximately $0.0010525952334290152$, so the resulting standard-deviation upper bound is approximately $0.0324437241$.

For $K$ independent label instances and their sample mean $\overline\beta_K$, the usual bounded-variable Bernstein inequality can therefore be applied with variance upper bound $V_*$ and centered absolute bound $1/2$:

$$
\Pr\left[\left|\overline\beta_K-\mathbb E\beta\right|\ge t\right]
\le2\exp\left(-\frac{Kt^2}{2(V_*+t/6)}\right).
\tag{15}
$$

**Derivation.** For a centered variable $X$ with $|X|\le B$ and $\mathbb EX^2\le V_*$, the power series and $p!\ge2\cdot3^{p-2}$ for integers $p\ge2$ give, when $0\le\lambda<3/B$,

$$
\begin{aligned}
\mathbb Ee^{\lambda X}
&\le1+V_*\sum_{p=2}^{\infty}\frac{\lambda^pB^{p-2}}{p!}\\
&\le1+\frac{V_*\lambda^2}{2(1-\lambda B/3)}
\le\exp\left(\frac{V_*\lambda^2}{2(1-\lambda B/3)}\right).
\end{aligned}
$$

Independence multiplies these moment-generating bounds for the $K$ centered observations. Markov's inequality applied to their exponential, with $\lambda=t/(V_*+Bt/3)$, yields the upper tail $\exp[-Kt^2/(2(V_*+Bt/3))]$. Applying the same argument to $-X$ and adding the two tails proves (15) with $B=1/2$. If $V_*=0$, the centered variables vanish almost surely and the bound is immediate. ∎

Writing $\ell=\ln(2/\alpha)$, a sufficient half-width for failure probability at most $\alpha$ is

$$
t_\alpha=\frac{\ell}{6K}
+\sqrt{\left(\frac{\ell}{6K}\right)^2+\frac{2V_*\ell}{K}}.
$$

For $K=20000$ and $\alpha=0.05$ at $n=16,m=12$, this is approximately $0.0006546274157171$. The guarantee concerns independent uniform label samples under the mathematical model. An empirical standard-error interval can be substantially narrower, but should be identified as an approximation rather than substituted for this bound without explanation.

## 7. Expectation bounds already give upper-tail guarantees

For every $t>0$, nonnegativity and Markov's inequality give

$$
\boxed{\Pr[\beta\ge t]\le\min\{1,\mu/t\}.}
\tag{16}
$$

If $m\le(1-\varepsilon)n$ for a fixed $0<\varepsilon<1$, then

$$
\mu<2^{-\varepsilon n-1}.
$$

Taking $t=2^{-\varepsilon n/2}$ shows

$$
\Pr[\beta\ge2^{-\varepsilon n/2}]
\le2^{-\varepsilon n/2-1}.
\tag{17}
$$

Thus an exponentially small expectation already yields an exponentially small bias with exponentially high probability, at a weaker exponent. For an inverse-polynomial target $t=n^{-a}$, the probability is at most $n^a2^{-\varepsilon n-1}$.

A sharper concentration theorem may improve these estimates, particularly near a threshold. It is not needed to establish the high-probability exclusion in (17). Whether a theorem is a publishable new contribution is a separate question about novelty and significance.

## 8. What a Paley–Zygmund argument supplies

A second moment can also establish a positive probability of obtaining a nontrivial signal. Suppose $L>0$ and $0<\theta<1$. By Cauchy–Schwarz,

$$
\mathbb E\beta
\le\theta L
+\sqrt{\mathbb E\beta^2\,\Pr[\beta\ge\theta L]}.
$$

Using the lower mean and upper second moment gives the Paley–Zygmund-type bound

$$
\boxed{
\Pr[\beta\ge\theta L]
\ge\frac{(1-\theta)^2L^2}{\mu^2+\operatorname{Var}Z}.
}
\tag{18}
$$

At $n=16,m=12$ and $\theta=1/2$, it guarantees

$$
\Pr[\beta\ge0.01504954715365518\ldots]
\ge0.1156410544769193\ldots.
$$

This is a lower bound on the probability of a substantial fraction of a mean lower bound. It is not a statement that the bias concentrates tightly around its mean, and it does not yield an efficient implementation of the optimal measurement.

## 9. Restricted supports and label-selected blocks

For $0\le r\le m$, define the truncated relation sum

$$
Z_r=\sum_{\substack{\delta\ {\rm modulo}\ \pm\\1\le h(\delta)\le r}}
2^{-h(\delta)}I_\delta.
$$

If a block $J=J(\mathbf k)$ of at most $r$ phase qubits is chosen using all classical labels, its optimal parity bias satisfies $\beta_J\le Z_r$ pointwise. This is the weighted bound from the main note. The selection is allowed to depend on labels, but not on earlier quantum outcomes carrying information about the secret.

The covariance calculation above applies without change to this truncated sum:

$$
\boxed{\mu_r:=\mathbb EZ_r
=\frac1{2N}\sum_{j=1}^{r}\binom mj,}
\tag{19}
$$

$$
\boxed{\sigma_r^2:=\operatorname{Var}Z_r
=\frac1{2N}\sum_{j=1}^{r}\binom mj2^{-j}
+\frac1{N^2}\sum_{j=1}^{r}\binom mj\left(\frac14-2^{-j}\right).}
\tag{20}
$$

All sums are empty when $r=0$. Since $\beta_J\le Z_r$, the one-sided variance inequality gives, for $t>0$,

$$
\boxed{
\Pr[\beta_J\ge\mu_r+t]
\le\frac{\sigma_r^2}{\sigma_r^2+t^2}.
}
\tag{21}
$$

For completeness, this inequality follows by applying Markov to $(Z_r-\mu_r+a)^2$ on the event $Z_r-\mu_r\ge t$, and minimizing $(\sigma_r^2+a^2)/(t+a)^2$ over $a\ge0$. If $\sigma_r^2>0$, the minimizer is $a=\sigma_r^2/t$; if the variance is zero, the event has probability zero. This argument applies to $Z_r$, so it does not assume that $\operatorname{Var}\beta_J\le\sigma_r^2$.

The Markov bound $\Pr[\beta_J\ge t]\le\min\{1,\mu_r/t\}$ remains available and can be stronger for some thresholds. For the single-output unitary circuit model of the main note, use $r=\min(m,2^d)$, where $d$ is the two-qubit gate depth. These probability bounds inherit that model's scope; they do not extend it to unrestricted feedforward or joint classical decoding of many quantum outputs.

## 10. Interpretation

The exact moments explain why independent-pair Poisson reasoning can severely underestimate fluctuations. The lower-mean calculation quantifies how collisions reduce the bias relative to the pair-count upper bound. Markov and the second-moment arguments address different probability questions, and neither changes the computational cost of implementing a measurement.

The numerical audit should therefore report the original individual observations, mean and median separately, empirical dispersion, and results from additional independent label instances. A population expectation bound, an observed sample median, and a measurement implementation guarantee are distinct objects.
