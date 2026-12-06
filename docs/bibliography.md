# Bibliography and version audit

Primary sources checked on **6 December 2026**. Dates refer to the specific event described; first submission, revision, date printed inside a PDF, and journal publication are not interchangeable.

## Foundations

**[B1]** Dave Bacon, Andrew M. Childs, Wim van Dam, *Optimal measurements for the dihedral hidden subgroup problem*. arXiv:quant-ph/0501044, first submitted 10 January 2005, v2 dated 26 April 2005; Chicago Journal of Theoretical Computer Science (2006), no. 2. [arXiv](https://arxiv.org/abs/quant-ph/0501044), [DOI](https://doi.org/10.4086/cjtcs.2006.002). Sections 7–8 are directly relevant to parity information and the cost of optimal measurement. The converse connection to subset sum has implementation restrictions and concerns quantum computation; it is not a theorem that every classical circuit compiler must output a witness.

**[B2]** Mark Ettinger, Peter Høyer, *On quantum algorithms for noncommutative hidden subgroups*. [arXiv:quant-ph/9807029](https://arxiv.org/abs/quant-ph/9807029). Establishes sufficiency of a number of oracle queries linear in $\log N$, without establishing efficient decoding of the resulting data. This information-theoretic query requirement must be distinguished from the sample consumption, running time, and storage of a particular sieve algorithm.

**[B3]** Greg Kuperberg, *A subexponential-time quantum algorithm for the dihedral hidden subgroup problem*. [arXiv:quant-ph/0302112](https://arxiv.org/abs/quant-ph/0302112). A relevant baseline for an algorithmic improvement, not a classical polynomial-time lower bound.

**[B4]** Greg Kuperberg, *Another subexponential-time quantum algorithm for the dihedral hidden subgroup problem*. [arXiv:1112.3333](https://arxiv.org/abs/1112.3333), preprint 2011; TQC publication 2013. Writing $n=\log_2N$, the abstract gives $2^{O(\sqrt n)}$ quantum time and classical space, with $O(n)$ quantum space, together with resource trade-offs. These algorithmic bounds do not assert the linear sample budget of [B2]. Time, classical storage, quantum storage, and oracle/sample consumption must be compared separately.

**[B5]** Richard Cleve, John Watrous, *Fast parallel circuits for the quantum Fourier transform*. [arXiv:quant-ph/0006004](https://arxiv.org/abs/quant-ph/0006004). A shallow QFT implementation does not supply the missing DCP measurement by itself.

## 2026 items raised in the review

**[B6]** Aparna Gupte, Seyoon Ragavan, Mark Zhandry, *A Fourier-Label Information-Loss Barrier for Dihedral Coset Algorithms*. [arXiv:2609.40062](https://arxiv.org/abs/2609.40062), submitted 30 September 2026. Its barrier applies to the stated Regev-style Fourier/subset-sum template with label loss. Its abstract identifies the Simon version of 11 August 2026 as the application. This does not establish the failure of every imaginable later revision or of all DCP algorithms.

**[B7]** Zvika Brakerski, Elena Kirshanova, Damien Stehlé, Weiqiang Wen, *Learning With Errors and Extrapolated Dihedral Cosets*. [arXiv:1710.08223v3](https://arxiv.org/abs/1710.08223v3). The arXiv history explicitly records **v3 on 26 November 2026**, with a comment that the version corrects statements in earlier versions. First submission: 23 October 2017; v2: 23 May 2019. Thus the revision date questioned in the review is verifiable. Quantitative uses of the reduction must rely on the current theorem hypotheses and parameters; this project does not instantiate an attack on ML-KEM.

**[B8]** Chenfeng Cao, Jens Eisert, *Measurement-Driven Quantum Advantages in Shallow Circuits*. [arXiv:2505.04705](https://arxiv.org/abs/2505.04705); [Physical Review Letters 136, 080601](https://journals.aps.org/prl/abstract/10.1103/4b99-xmqn), DOI 10.1103/4b99-xmqn. The journal page records **23 February 2026** as publication date. ArXiv records v1 on 7 May 2025, v2 on 12 January 2026, and v3 submitted on 21 March 2026; the v3 PDF carries an internal date of 24 March 2026. These are different dates for different events. Its measurement/feedforward model is outside our single-output unitary-cone theorem. Its complexity-based sampling advantage uses assumptions; it is not an unconditional efficient solution of DCP.

Additional references supplied in the review were checked at their primary records: [Wen–Zheng, ePrint 2026/155](https://eprint.iacr.org/2026/155), [Gupte, ePrint 2026/2925](https://eprint.iacr.org/2026/2925), and [Simon, ePrint 2026/1591](https://eprint.iacr.org/2026/1591). None is used as a premise for the finite-dimensional theorems proved in this repository. Applying their cryptographic consequences would require checking the exact problem variants, noise parameters, and allowed sample counts.

## Formal verification

**[B9]** Leonardo de Moura, Sebastian Ullrich, *The Lean 4 Theorem Prover and Programming Language*, CADE-28 (2021). [DOI](https://doi.org/10.1007/978-3-030-79876-5_37), [official Lean learning and documentation page](https://lean-lang.org/learn/). The checked version in this repository is pinned for reproducibility; it is not advertised as the newest available Lean release.

## Additional foundational references

**[B10]** Oded Regev, *Quantum Computation and Lattice Problems*. SIAM Journal on Computing **33**(3), 738–760 (2004); preliminary version at FOCS 2002. [arXiv:cs/0304005](https://arxiv.org/abs/cs/0304005), [DOI](https://doi.org/10.1137/S0097539703440678), [author-hosted paper](https://cims.nyu.edu/~regev/papers/quantum_average.pdf). Establishes a quantum connection from promised unique shortest-vector problems to a coset-sampling solution of the dihedral hidden subgroup problem, and an approach through average-case subset sum. The exact promise and reduction hypotheses matter; this is not a reduction from arbitrary 0–1 ILP to DCP.

**[B11]** Oded Regev, *A Subexponential Time Algorithm for the Dihedral Hidden Subgroup Problem with Polynomial Space* (2004). [arXiv:quant-ph/0406151](https://arxiv.org/abs/quant-ph/0406151). The stated running time is $2^{O(\sqrt{\log N\log\log N})}=2^{O(\sqrt{n\log n})}$ for $n=\log_2N$, with polynomial space. This is a different result from the lattice reduction in [B10], and its exponent should not be simplified to the $2^{O(\sqrt n)}$ bound in [B4].

**[B12]** Russell Impagliazzo, Moni Naor, *Efficient Cryptographic Schemes Provably as Secure as Subset Sum*. Journal of Cryptology **9**, 199–216 (1996). [DOI](https://doi.org/10.1007/BF00189260), [publisher PDF](https://link.springer.com/content/pdf/10.1007/BF00189260.pdf). Proposition 1.1 distinguishes nearly injective and nearly uniform subset-sum regimes on opposite sides of density one. Its dense-regime proof combines an expectation estimate with Markov's inequality to obtain a statement holding outside an exponentially small fraction of label choices. This provides classical subset-sum context; [B1, Section 7] is the direct reference for the quantum parity-information threshold.
