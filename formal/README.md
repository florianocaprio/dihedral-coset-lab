# Formal core of the DCP parity criterion

This project contains a proof compiled and checked with **Lean 4.19.0**, using **Mathlib v4.19.0** pinned to commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

The verification covers exact identities in finite Fourier analysis and an existential distinguishability criterion. It does not establish a quantum advantage, computational hardness, or the existence of a new efficient algorithm.

## Main result

Let $N>0$, let $h\in\mathbb Z_N$ satisfy $h+h=0$, and let $f:B\to\mathbb Z_N$, where $B$ is finite and nonempty. Write

$$\chi(a)=\exp(2\pi i a/N).$$

The source uses Mathlib's canonical character `ZMod.stdAddChar`. The two kernels are defined directly by Fourier sums:

$$
K_\pm(x,y)=\frac1{N|B|}\sum_{s\in\mathbb Z_N}
[1\pm\chi(sh)]\chi(s(f(x)-f(y))).
$$

The formal proof establishes

$$
K_+(x,y)-K_-(x,y)=
\begin{cases}
2/|B| & \text{if } f(x)-f(y)=h,\\
0 & \text{otherwise}.
\end{cases}
$$

This yields the exact equivalence

$$K_+\ne K_-\iff\exists x,y\in B:\ f(x)-f(y)=h.$$

For $h\ne0$, the proof also verifies $\chi(sh)=(-1)^{\operatorname{val}(s)}$. Thus the weights $1\pm\chi(sh)$ are exactly twice the indicators of the parity of the canonical representative. The identities `evenKernel_eq_parity_sum` and `oddKernel_eq_parity_sum` make the connection to sums conditioned on parity explicit. The identity `phase_outer` verifies the phase factor in each entry of the outer product.

For the Boolean cube $B=\{0,1\}^r$ and

$$f(x)=\sum_j k_jx_j,$$

the result is further specialized and proved in both directions:

$$
K_+\ne K_-\iff
\exists\delta\in\{-1,0,1\}^r:\quad
\sum_j\delta_jk_j=h\pmod N.
$$

The forward implication takes $\delta=x-y$. Conversely, every vector with coefficients in $\{-1,0,1\}$ is constructed as the difference of two Boolean strings. The identities $q+q=0$ and $q\ne0$ in $\mathbb Z_{2q}$, for $q>0$, are also verified. Hence $h=N/2$ can be used when the modulus is even.

**The existential quantifier is essential.** The theorem does not provide an efficient classical algorithm for extracting $\delta$ from a circuit description. It does not imply that every distinguishing circuit must first solve a subset-sum instance explicitly within its classical control.

## Verified statements

| Lean statement | Content |
| --- | --- |
| `phase_sum` | Exact character orthogonality on $\mathbb Z_N$. |
| `phase_conj`, `phase_outer` | Complex conjugation and the phase factor of the outer product. |
| `spectral_peak` | Normalized correlation equal to 1 at the correct frequency and 0 elsewhere. |
| `phase_of_nonzero_involution` | The character of a nonzero element of order two equals $-1$. |
| `phase_mul_involution` | The parity identity $\chi(sh)=(-1)^{\operatorname{val}(s)}$. |
| `even_weight`, `odd_weight` | Identification of parity weights with indicator functions. |
| `evenKernel_eq_parity_sum`, `oddKernel_eq_parity_sum` | Explicit expressions as Fourier sums over the parity sectors. |
| `kernel_difference` | The exact entrywise formula for the difference between the kernels. |
| `kernels_ne_iff_relation` | A necessary and sufficient existential criterion for a general frequency map. |
| `signedDifference_values`, `cubeFrequency_sub` | Construction of the signed vector and the Boolean-cube frequency identity. |
| `signed_relation_of_cube_kernels_ne` | Necessity of the signed relation. |
| `cube_kernels_ne_iff_signed_relation` | Exact equivalence with the signed relation on the Boolean cube. |
| `half_add_half`, `half_ne_zero` | Properties of the half-period in $\mathbb Z_{2q}$. |

## Scope and limitations

Matrices are represented as functions `B → B → ℂ`; the project does not use a library of physical objects representing quantum states. The identity between their entries is verified. Positivity, unit trace, and a general interface to measurement operations are not formalized separately.

The following are outside the scope of this project:

- a complete representation of the DCP and state preparation;
- X/Y measurement probabilities, Hoeffding's inequality, and the associated union bound;
- the trace norm and Helstrom's theorem;
- the circuit model and the growth of the causal cone;
- probabilistic counting of relations and the asymptotic depth bound;
- an algorithm for finding witnesses, its complexity, and any quantum/classical separation;
- a claim of novelty relative to the literature.

Using this formal core in a broader proof requires checking its hypotheses and establishing these additional steps. A correct identity does not automatically certify every informal conclusion built upon it.

## Reproducing the verification

Prerequisites: Git and `elan`/Lean. The `lean-toolchain` file selects the exact Lean version. The manifest also pins transitive dependencies.

From the `formal` directory:

```bash
lake exe cache get Mathlib/Analysis/SpecialFunctions/Complex/CircleAddChar.lean Mathlib/Tactic.lean
lake build
lake env lean DCPParity.lean
```

The first command downloads the compiled Mathlib objects required by the project. Without the cache, Lake can compile the dependencies, at a greater cost in time and memory.

The final command checks the source again and prints the axiomatic dependencies of the main theorems. The original verification used the official Lean 4.19.0 binary and the same Mathlib revision; the exact command and its output are recorded in `verification.log`.

## Proof audit

`DCPParity.lean` introduces no axioms and contains no admitted proofs. The `#print axioms` commands report only standard Lean/Mathlib axioms:

```text
propext, Classical.choice, Quot.sound
```

The output does not contain `sorryAx`. The elementary half-period results use a subset of these axioms. This is a kernel-checked proof within Lean's standard foundations; it is not a claim of a proof without any axioms.

`verification.log` also records the SHA-256 hash of the checked source. Toolchain, Mathlib, and `.lake` directories are excluded from the project materials.

A subsequent [complete axiom audit](axiom_audit.log) records the exact command, standard input, and output for **all 23 theorem declarations**, with exit status 0. The source hash is unchanged. The new probability and moment arguments in [the mathematical appendix](../docs/parity_moments.md) remain outside this formalization.
