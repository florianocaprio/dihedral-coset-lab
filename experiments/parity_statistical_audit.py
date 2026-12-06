#!/usr/bin/env python3
"""Independent statistical audit of the n=16, m=12 parity-bias experiment.

The audit enumerates all Boolean subset sums, rather than using the earlier
residue-count dynamic program. It preserves the original experimental files.
Counts and pair counts are exact integers; square roots use float64 arithmetic.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import platform
import sys
import time
from pathlib import Path

import numpy as np


def enumerate_counts(labels, n):
    """Count residues by explicitly enumerating the 2**m Boolean assignments."""
    values = np.asarray(labels, dtype=np.int64)
    if not 1 <= n <= 24 or not 1 <= len(values) <= 24:
        raise ValueError('This audit supports 1 <= n,m <= 24')
    modulus = 1 << n
    if values.ndim != 1 or np.any(values < 0) or np.any(values >= modulus):
        raise ValueError('Labels must be a nonempty vector of canonical residues')
    subset_sums = np.zeros(1, dtype=np.int64)
    for label in values:
        subset_sums = np.concatenate((subset_sums, (subset_sums + label) & (modulus - 1)))
    counts = np.bincount(subset_sums, minlength=modulus)
    assert int(counts.sum()) == 1 << len(values)
    return counts


def metrics(counts, m):
    half = len(counts) // 2
    products = counts[:half] * counts[half:]
    pair_count = int(products.sum())
    occupied_pairs = int(np.count_nonzero(products))
    total = 1 << m
    beta = float(np.sqrt(products.astype(np.float64)).sum() / total)
    z = pair_count / total
    lower_bound = occupied_pairs / total
    assert lower_bound - 1e-14 <= beta <= min(0.5, z) + 1e-14
    repeated = counts > 1
    return dict(beta=beta, z=z, antipodal_pair_count=pair_count,
                occupied_antipodal_pairs=occupied_pairs,
                occupied_residues=int(np.count_nonzero(counts)),
                repeated_residues=int(np.count_nonzero(repeated)),
                assignments_in_repeated_residues=int(counts[repeated].sum()),
                max_residue_count=int(counts.max()))


def statistics(values):
    values = np.asarray(values, dtype=np.float64)
    sd = float(values.std(ddof=1))
    return dict(count=len(values), mean=float(values.mean()), median=float(np.median(values)),
                sample_sd=sd, standard_error_of_mean=sd / math.sqrt(len(values)),
                minimum=float(values.min()), maximum=float(values.max()),
                quantiles={str(p): float(np.quantile(values, p))
                           for p in (0.01, 0.05, 0.25, 0.75, 0.95, 0.99)})


def wilson_interval(successes, trials, z=1.959963984540054):
    """Approximate 95% Wilson score interval for a binomial probability."""
    p = successes / trials
    denominator = 1 + z*z/trials
    center = (p + z*z/(2*trials)) / denominator
    radius = z * math.sqrt(p*(1-p)/trials + z*z/(4*trials*trials)) / denominator
    return [center-radius, center+radius]


def verify_original(path, n, m):
    from parity_advantage import counts_and_beta
    selected = [row for row in csv.DictReader(path.open())
                if int(row['n']) == n and int(row['m']) == m]
    if len(selected) < 2:
        raise ValueError('The original data must contain at least two matching rows')
    beta, z, records = [], [], []
    for row in selected:
        labels = json.loads(row['labels'])
        counts = enumerate_counts(labels, n)
        calculated = metrics(counts, m)
        previous_counts, previous_beta = counts_and_beta(labels, n)
        assert np.array_equal(counts, previous_counts)
        assert abs(calculated['beta'] - previous_beta) < 1e-14
        assert abs(calculated['beta'] - float(row['optimal_bias'])) < 1e-14
        beta.append(calculated['beta']); z.append(calculated['z'])
        records.append(dict(trial=int(row['trial']), labels=labels, **calculated))
    return dict(beta=statistics(beta), z=statistics(z), records=records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=2026120603)
    parser.add_argument('--trials', type=int, default=20000)
    parser.add_argument('--n', type=int, default=16)
    parser.add_argument('--m', type=int, default=12)
    parser.add_argument('--group-size', type=int, default=20)
    parser.add_argument('--original', type=Path,
                        default=Path(__file__).with_name('parity_advantage_raw.csv'))
    parser.add_argument('--output-dir', type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    if (args.seed < 0 or args.trials < 2 or args.group_size < 2
            or args.trials < 2*args.group_size or not 1 <= args.n <= 24
            or not 1 <= args.m <= 24):
        parser.error('Require a nonnegative seed, valid n,m, and at least two complete groups')
    start = time.perf_counter()
    original = verify_original(args.original, args.n, args.m)
    modulus, total = 1 << args.n, 1 << args.m
    rng = np.random.default_rng(args.seed)
    beta_values, z_values, rows = [], [], []
    validation_cases = len(original['records'])
    from parity_advantage import counts_and_beta
    for trial in range(args.trials):
        labels = rng.integers(0, modulus, size=args.m, dtype=np.int64)
        counts = enumerate_counts(labels, args.n)
        result = metrics(counts, args.m)
        if trial < 100:
            old_counts, old_beta = counts_and_beta(labels, args.n)
            assert np.array_equal(counts, old_counts)
            assert abs(result['beta']-old_beta) < 1e-14
            validation_cases += 1
        beta_values.append(result['beta']); z_values.append(result['z'])
        rows.append(dict(trial=trial,
                         labels=json.dumps(labels.tolist(), separators=(',', ':')),
                         **{key: f'{value:.17g}' if isinstance(value, float) else value
                            for key,value in result.items()}))
    beta_array, z_array = np.array(beta_values), np.array(z_values)
    beta_stats, z_stats = statistics(beta_array), statistics(z_array)
    groups = args.trials // args.group_size
    group_values = beta_array[:groups*args.group_size].reshape(groups, args.group_size)
    medians, means = np.median(group_values, axis=1), group_values.mean(axis=1)
    median_exceed = int(np.count_nonzero(medians >= original['beta']['median']))
    mean_exceed = int(np.count_nonzero(means >= original['beta']['mean']))
    z_mean = (total-1)/(2*modulus)
    a = (1.5 ** args.m)-1
    z_variance = a/(2*modulus) + ((total-1)/4-a)/(modulus*modulus)
    mean_bias_lower = z_mean - (1-1/math.sqrt(2))*(total-1)*(total-2)/(modulus*modulus)
    variance_beta_upper = z_variance+z_mean*z_mean-max(0.0,mean_bias_lower)**2
    normal_half_width = 1.959963984540054 * beta_stats['standard_error_of_mean']
    hoeffding_half_width = 0.5 * math.sqrt(math.log(40)/(2*args.trials))
    bernstein_linear = 0.5*math.log(40)/(3*args.trials)
    bernstein_half_width = bernstein_linear+math.sqrt(
        2*variance_beta_upper*math.log(40)/args.trials+bernstein_linear**2)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    raw_path = args.output_dir/'parity_statistical_audit_raw.csv'
    with raw_path.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    metadata = dict(
        n=args.n, N=modulus, m=args.m, seed=args.seed, trials=args.trials,
        rng='numpy.random.default_rng / PCG64',
        label_sampling='independent pseudorandom uniform integer draws in [0, N)',
        algorithm='explicit enumeration of all Boolean subset sums, followed by bincount',
        count_arithmetic='exact int64 counts and antipodal pair counts within input limits',
        beta_arithmetic='float64 square roots and summation',
        original_data_sha256=hashlib.sha256(args.original.read_bytes()).hexdigest(),
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        raw_data_sha256=hashlib.sha256(raw_path.read_bytes()).hexdigest(),
        reference_dp_source_sha256=hashlib.sha256(
            Path(__file__).with_name('parity_advantage.py').read_bytes()).hexdigest(),
        numpy_version=np.__version__, python_version=sys.version, platform=platform.platform(),
        dp_cross_checks=validation_cases,
        original=original,
        independent_sample=dict(beta=beta_stats, z=z_stats,
            normal_approximate_95_percent_mean_beta_interval=[
                beta_stats['mean']-normal_half_width, beta_stats['mean']+normal_half_width],
            hoeffding_95_percent_mean_beta_interval=[
                max(0,beta_stats['mean']-hoeffding_half_width),
                min(0.5,beta_stats['mean']+hoeffding_half_width)],
            bernstein_95_percent_mean_beta_interval=[
                max(0,beta_stats['mean']-bernstein_half_width),
                min(0.5,beta_stats['mean']+bernstein_half_width)],
            bernstein_half_width=bernstein_half_width,
            beta_mean_interval_note='Normal interval is an asymptotic approximation; Hoeffding and Bernstein use beta in [0,1/2] and independent samples. Bernstein uses the analytic variance upper bound, not an estimated sample variance.',
            zero_bias=int(np.count_nonzero(beta_array == 0)),
            mean_repeated_residues=float(np.mean([row['repeated_residues'] for row in rows])),
            mean_assignments_in_repeated_residues=float(np.mean([
                row['assignments_in_repeated_residues'] for row in rows]))),
        independent_groups=dict(size=args.group_size, complete_groups=groups,
            unused_trials=args.trials-groups*args.group_size,
            medians=statistics(medians), means=statistics(means),
            median_at_least_original_count=median_exceed,
            median_at_least_original_frequency=median_exceed/groups,
            median_tail_wilson_95_percent_interval=wilson_interval(median_exceed,groups),
            mean_at_least_original_count=mean_exceed,
            mean_at_least_original_frequency=mean_exceed/groups,
            mean_tail_wilson_95_percent_interval=wilson_interval(mean_exceed,groups),
            interpretation='Disjoint groups of independent new instances; empirical reference frequencies, not a pre-registered hypothesis test.'),
        rigorous_mean_bias_bracket=dict(
            lower=max(0.0,mean_bias_lower), upper=min(0.5,z_mean),
            formula='mu - (1 - 1/sqrt(2))*(2^m - 1)*(2^m - 2)/N^2 <= E beta <= mu; mu=(2^m - 1)/(2N)',
            interpretation='Mathematical population-mean bounds, not a confidence interval; endpoints evaluated in float64.'),
        rigorous_beta_variance_upper_bound=variance_beta_upper,
        exact_pair_count_moments=dict(mean_z=z_mean, variance_z=z_variance,
            sd_z=math.sqrt(z_variance), mean_antipodal_pair_count=total*z_mean,
            sd_antipodal_pair_count=total*math.sqrt(z_variance),
            naive_poisson_sd_of_z=math.sqrt(total*z_mean)/total,
            sd_ratio_to_naive_poisson=math.sqrt(z_variance)/(math.sqrt(total*z_mean)/total)),
        total_wall_seconds=time.perf_counter()-start)
    summary_path = args.output_dir/'parity_statistical_audit_summary.json'
    summary_path.write_text(json.dumps(metadata,indent=2)+'\n')
    print(json.dumps({key:value for key,value in metadata.items()
                      if key not in ('original',)},indent=2))


if __name__ == '__main__':
    main()
