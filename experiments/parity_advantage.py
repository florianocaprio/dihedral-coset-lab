#!/usr/bin/env python3
"""Exact subset-sum counts and floating evaluation of optimal DCP parity bias.

beta = 2^(-m) sum_{u=0}^{N/2-1} sqrt(c[u] c[u+N/2]),
where c[u] counts Boolean subset sums, N=2^n, and the secret is uniform.
The optimum is information-theoretic; this script does not implement its POVM.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np

from signed_relations import solve, validate_cli, validate_instance


def counts_and_beta(labels, n):
    # Check before allocating or executing the DP: 2^m must fit signed int64.
    labels = validate_instance(labels, n, max_m=62)
    n = int(n)
    N = 1 << n
    counts = np.zeros(N, dtype=np.int64)
    counts[0] = 1
    for k in labels:
        counts = counts + np.roll(counts, int(k))
    m = len(labels)
    assert m < 63 and int(counts.sum()) == 1 << m
    a = counts[:N//2].astype(np.float64)
    b = counts[N//2:].astype(np.float64)
    beta = float(np.sqrt(a*b).sum() / (1 << m))
    assert -1e-14 <= beta <= 0.5 + 1e-14
    return counts, beta


def density_beta(labels, n):
    N, m = 1 << n, len(labels)
    indices = np.arange(1 << m, dtype=np.int64)
    bits = ((indices[:, None] >> np.arange(m)) & 1)
    subset_sums = (bits @ np.asarray(labels)) % N
    densities = []
    for parity in [0, 1]:
        secrets = np.arange(parity, N, 2)
        states = np.exp(2j*np.pi*((secrets[:, None]*subset_sums[None, :])%N)/N)
        states /= np.sqrt(1 << m)
        densities.append(np.einsum('si,sj->ij', states, np.conj(states))/(N//2))
    return float(np.abs(np.linalg.eigvalsh(densities[0]-densities[1])).sum()/4)


def validate(seed):
    rng = np.random.default_rng(seed)
    cases = 0
    for n in [2, 4, 6]:
        for m in [1, 3, 5]:
            for _ in range(2):
                labels = rng.integers(1 << n, size=m)
                _, formula = counts_and_beta(labels, n)
                direct = density_beta(labels, n)
                assert abs(formula-direct) < 1e-12, (labels, formula, direct)
                cases += 1
    counts, beta = counts_and_beta([1, 2, 4, 8, 17], 6)
    minimum, witness = solve([1, 2, 4, 8, 17], 6)
    assert beta == 1/32 and minimum == 5
    return cases+1, dict(n=6, N=64, labels=[1, 2, 4, 8, 17],
                         min_support=minimum, witness=witness,
                         beta=beta, optimal_success=0.5+beta,
                         counts_nonzero={str(i):int(c) for i,c in enumerate(counts) if c})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=2026120602)
    parser.add_argument('--trials', type=int, default=20)
    parser.add_argument('--n', type=int, nargs='+', default=[8, 12, 16])
    parser.add_argument('--m', type=int, nargs='+', default=[8, 12, 16, 20, 24])
    parser.add_argument('--output-dir', type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    validate_cli(parser, args, max_m=62)
    started = time.perf_counter()
    validation_cases, example = validate(args.seed+1)
    rng = np.random.default_rng(args.seed)
    rows, summaries = [], []
    for n in args.n:
        for m in args.m:
            betas, supports = [], []
            for trial in range(args.trials):
                labels = rng.integers(1 << n, size=m)
                counts, beta = counts_and_beta(labels, n)
                if m <= 20:
                    minimum, _ = solve(labels, n)
                    min_status = 'no_relation' if minimum is None else 'found'
                    assert (minimum is not None) == (beta > 0)
                else:
                    minimum, min_status = None, 'not_computed'
                betas.append(beta)
                if minimum is not None:
                    supports.append(minimum)
                rows.append(dict(n=n, N=1 << n, m=m, trial=trial,
                                 labels=json.dumps(labels.tolist(), separators=(',', ':')),
                                 optimal_bias=f'{beta:.17g}',
                                 optimal_success=f'{0.5+beta:.17g}',
                                 occupied_residues=int(np.count_nonzero(counts)),
                                 max_residue_count=int(counts.max()),
                                 min_support='' if minimum is None else minimum,
                                 min_support_status=min_status))
            item = dict(n=n, m=m, trials=args.trials,
                        zero_bias=sum(beta == 0 for beta in betas),
                        mean_bias=float(np.mean(betas)),
                        median_bias=float(np.median(betas)),
                        min_bias=min(betas), max_bias=max(betas),
                        median_support_if_computed_and_found=(float(np.median(supports))
                                                              if supports else None))
            summaries.append(item)
            print(json.dumps(item), flush=True)
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    with (out / 'parity_advantage_raw.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    metadata = dict(seed=args.seed, trials_per_setting=args.trials,
                    n_values=args.n, m_values=args.m, total_instances=len(rows),
                    validation_cases=validation_cases,
                    rng='numpy.random.default_rng / PCG64',
                    numpy_version=np.__version__, python_version=sys.version,
                    platform=platform.platform(),
                    total_wall_seconds=time.perf_counter()-started,
                    count_arithmetic=f'exact int64; all counts and total at most 2^{max(args.m)}',
                    bias_arithmetic='float64 evaluation of exact-count square-root formula',
                    complexity='counts DP O(m*2^n) time and O(2^n) memory; not polynomial in n',
                    source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    signed_relations_source_sha256=hashlib.sha256(
                        Path(__file__).with_name('signed_relations.py').read_bytes()).hexdigest(),
                    analytic_example=example, summaries=summaries)
    (out / 'parity_advantage_summary.json').write_text(json.dumps(metadata, indent=2)+'\n')
    print(json.dumps({key:value for key,value in metadata.items()
                      if key not in ('summaries', 'analytic_example')}), flush=True)


if __name__ == '__main__':
    main()
