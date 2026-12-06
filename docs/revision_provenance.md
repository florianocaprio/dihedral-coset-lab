# Revision provenance and audit convention

## Historical experiment revisions

GitHub's commit comparison confirms that `48c2d8f0468a1d9892975d2424eba46ada625846` is the direct parent of `7f529b5e5cc055b8d20116bff56dc7da01b4c82e` in this repository.

| Revision | Recorded change | Interpretation |
| --- | --- | --- |
| `48c2d8f0468a1d9892975d2424eba46ada625846` | Translate all documentation and figures into English | Includes the original exploratory studies |
| `7f529b5e5cc055b8d20116bff56dc7da01b4c82e` | Audit parity-bias statistics and derive exact moment bounds | Adds the 20,000-instance audit, exact moments, expanded statistical documentation, and full axiom audit |

The comparison reports one added commit and no divergent commits. The original exploratory data remain preserved; the larger audit supplements them. The Lean source is unchanged between these two revisions. The added axiom audit is a verification record, not a new mathematical formalization.

[Exact revision comparison](https://github.com/florianocaprio/dihedral-coset-lab/compare/48c2d8f0468a1d9892975d2424eba46ada625846...7f529b5e5cc055b8d20116bff56dc7da01b4c82e)

## Manuscript repository

The separate manuscript repository is [DCP-Parity-Paper](https://github.com/florianocaprio/DCP-Parity-Paper). Its version 1.1 at `a9e851b7a34763ccd15195f8f3ef1eb38582b7c9` cites the frozen experimental revision `7f529b5e5cc055b8d20116bff56dc7da01b4c82e`. These are revisions in different repositories; they are not interchangeable identifiers.

## Canonical numerical convention

The convention in the mathematical note and the manuscript is

$$
\beta=P_{\rm opt}-\frac12,\qquad P_{\rm opt}=\frac12+\beta.
$$

For the 20,000-case audit at $n=16,m=12$:

| Statistic | Bias | Optimal success probability |
| --- | ---: | ---: |
| Sample mean | 0.030227037839520462 | 0.5302270378395204 |
| Sample median | 0.0224609375 | 0.5224609375 |

There are 420 zero-bias cases (2.1%) and 19,580 nonzero-bias cases (97.9%). The historical 20-case median, 0.03321328871102115, yields 0.5332132887110212 success. Among 1,000 disjoint groups of 20 audit cases, 48 group medians and 37 group means reach or exceed the corresponding historical thresholds. These are exploratory comparison frequencies.

The audit CSV SHA-256 is `2a50a60fbb16c37c93703fbbda161d8691697bedfa7e41fb276b019fdfadd52b`.

The documentation cleanup recomputes these summaries from the existing CSV. It does not claim another independent 20,000-case experiment or a new Lean build.
