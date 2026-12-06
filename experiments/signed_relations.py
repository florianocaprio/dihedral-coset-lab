#!/usr/bin/env python3
"""Exact minimum-support signed modular relations by meet in the middle.

Find delta in {-1, 0, 1}^m with dot(delta, labels) = 2^(n-1) mod 2^n.
All 3^(m/2) assignments of each half are considered; no search cutoff.
Only the least-weight assignment is retained for each half-residue.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import platform
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np


MAX_N = 62  # residues + labels remain within signed int64
MAX_HALF_WIDTH = 0
while 3 ** (MAX_HALF_WIDTH + 1) <= np.iinfo(np.intp).max:
    MAX_HALF_WIDTH += 1
MAX_M = 2 * MAX_HALF_WIDTH


def validate_instance(labels, n, *, max_m=MAX_M):
    if isinstance(n, (bool, np.bool_)) or not isinstance(n, (int, np.integer)):
        raise ValueError('n must be an integer')
    if not 1 <= int(n) <= MAX_N:
        raise ValueError(f'n must lie in [1, {MAX_N}] for safe int64 arithmetic')
    raw = np.asarray(labels)
    if raw.ndim != 1 or not 1 <= raw.size <= max_m:
        raise ValueError(f'labels must be a nonempty vector of length at most {max_m}')
    modulus = 1 << int(n)
    values = raw.tolist()
    if any(isinstance(k, (bool, np.bool_)) or not isinstance(k, (int, np.integer))
           for k in values):
        raise ValueError('labels must contain integers')
    if any(not 0 <= int(k) < modulus for k in values):
        raise ValueError('labels must be canonical residues in [0, 2^n)')
    return np.asarray(values, dtype=np.int64)


def validate_cli(parser, args, *, max_m=MAX_M):
    if args.trials <= 0:
        parser.error('--trials must be positive')
    if args.seed < 0:
        parser.error('--seed must be nonnegative')
    if any(not 1 <= n <= MAX_N for n in args.n):
        parser.error(f'each --n must lie in [1, {MAX_N}] for safe int64 arithmetic')
    if any(not 1 <= m <= max_m for m in args.m):
        parser.error(f'each --m must lie in [1, {max_m}]')


def half_table(labels: np.ndarray, modulus: int):
    residues = np.zeros(1, dtype=np.int64)
    weights = np.zeros(1, dtype=np.int16)
    mask = modulus - 1
    for label in labels:
        residues = np.concatenate((residues, (residues + label) & mask,
                                    (residues - label) & mask))
        weights = np.concatenate((weights, weights + 1, weights + 1))
    # Primary key: residue. Secondary key: weight. First entry is a minimum.
    order = np.lexsort((weights, residues))
    sorted_residues = residues[order]
    first = np.r_[True, sorted_residues[1:] != sorted_residues[:-1]]
    representatives = order[first]
    return residues[representatives], weights[representatives], representatives


def decode_assignment(code: int, length: int) -> list[int]:
    result = []
    for _ in range(length):
        code, digit = divmod(code, 3)
        result.append((0, 1, -1)[digit])
    return result


def solve(labels: list[int] | np.ndarray, n: int):
    labels = validate_instance(labels, n)
    n = int(n)
    modulus, target = 1 << n, 1 << (n - 1)
    split = len(labels) // 2
    left_r, left_w, left_code = half_table(labels[:split], modulus)
    right_r, right_w, right_code = half_table(labels[split:], modulus)
    wanted = (target - right_r) & (modulus - 1)
    positions = np.searchsorted(left_r, wanted)
    valid = positions < len(left_r)
    clipped = np.minimum(positions, len(left_r) - 1)
    valid &= left_r[clipped] == wanted
    candidates = np.flatnonzero(valid)
    if not len(candidates):
        return None, None
    costs = left_w[positions[candidates]] + right_w[candidates]
    right_index = int(candidates[int(np.argmin(costs))])
    left_index = int(positions[right_index])
    minimum = int(left_w[left_index] + right_w[right_index])
    witness = (decode_assignment(int(left_code[left_index]), split)
               + decode_assignment(int(right_code[right_index]), len(labels)-split))
    assert sum(value != 0 for value in witness) == minimum
    # Python integers avoid overflow in the final witness certificate.
    assert sum(int(k) * d for k, d in zip(labels, witness)) % modulus == target
    return minimum, witness


def brute_force(labels: list[int] | np.ndarray, n: int):
    modulus, target = 1 << n, 1 << (n - 1)
    best = None
    for delta in itertools.product((-1, 0, 1), repeat=len(labels)):
        if sum(int(a) * d for a, d in zip(labels, delta)) % modulus == target:
            weight = sum(d != 0 for d in delta)
            if best is None or weight < best:
                best = weight
    return best


def validation(seed: int):
    rng = np.random.default_rng(seed)
    cases = 0
    # Independent exhaustive enumeration, including infeasible cases.
    for n in (2, 4, 8, 12):
        for m in (1, 2, 4, 6, 8):
            for _ in range(5):
                labels = rng.integers(1 << n, size=m)
                actual, _ = solve(labels, n)
                expected = brute_force(labels, n)
                assert actual == expected, (n, labels, actual, expected)
                cases += 1
    # Fixed examples: sign, target, infeasibility and collision compression.
    for labels, n, expected in (([3, 35], 6, 2), ([3, 11], 6, None),
                                ([0, 0], 5, None), ([16, 0], 5, 1),
                                ([3, 3, 3, 3], 3, 4), ([1], 1, 1)):
        assert solve(labels, n)[0] == expected
        cases += 1
    return cases


def support_union_bound(m: int, n: int, r: int) -> float:
    # +/- delta give the SAME event because target = -target modulo 2^n.
    count_up_to_sign = sum(math.comb(m, j) * (1 << (j - 1))
                           for j in range(1, r + 1))
    return min(1.0, count_up_to_sign / (1 << n))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=2026120601)
    parser.add_argument('--trials', type=int, default=100)
    parser.add_argument('--n', type=int, nargs='+', default=[8, 12, 16, 20, 24])
    parser.add_argument('--m', type=int, nargs='+', default=[12, 16, 20, 22])
    parser.add_argument('--output-dir', type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    validate_cli(parser, args)
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    validations = validation(args.seed + 1)
    rng = np.random.default_rng(args.seed)
    rows = []
    summary = []
    for n in args.n:
        for m in args.m:
            group_started = time.perf_counter()
            histogram = Counter()
            supports = []
            for trial in range(args.trials):
                labels = rng.integers(1 << n, size=m)
                t0 = time.perf_counter()
                minimum, witness = solve(labels, n)
                elapsed = time.perf_counter() - t0
                histogram['none' if minimum is None else str(minimum)] += 1
                if minimum is not None:
                    supports.append(minimum)
                rows.append(dict(n=n, N=1 << n, m=m, trial=trial,
                                 min_support='' if minimum is None else minimum,
                                 status='no_relation' if minimum is None else 'found',
                                 labels=json.dumps(labels.tolist(), separators=(',', ':')),
                                 witness=json.dumps(witness, separators=(',', ':')),
                                 solver_seconds=f'{elapsed:.9f}'))
            item = dict(n=n, N=1 << n, m=m, trials=args.trials,
                        found=len(supports), no_relation=args.trials-len(supports),
                        support_histogram=dict(sorted(histogram.items(),
                            key=lambda pair: 100000 if pair[0]=='none' else int(pair[0]))),
                        minimum_if_found=min(supports) if supports else None,
                        median_if_found=float(np.median(supports)) if supports else None,
                        maximum_if_found=max(supports) if supports else None,
                        group_seconds=time.perf_counter()-group_started)
            summary.append(item)
            print(json.dumps(item), flush=True)
    with (out / 'signed_relations_raw.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    with (out / 'signed_relations_cdf.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=['n', 'm', 'support_at_most',
                                                  'empirical_probability', 'union_upper_bound'])
        writer.writeheader()
        for item in summary:
            cumulative = 0
            for r in range(1, item['m'] + 1):
                cumulative += item['support_histogram'].get(str(r), 0)
                writer.writerow(dict(n=item['n'], m=item['m'], support_at_most=r,
                                     empirical_probability=cumulative/item['trials'],
                                     union_upper_bound=support_union_bound(item['m'], item['n'], r)))
    metadata = dict(seed=args.seed, trials_per_setting=args.trials,
                    n_values=args.n, m_values=args.m,
                    total_instances=len(rows), validation_cases=validations,
                    rng='numpy.random.default_rng / PCG64',
                    numpy_version=np.__version__, python_version=sys.version,
                    platform=platform.platform(),
                    total_wall_seconds=time.perf_counter()-started,
                    algorithm='exact meet-in-the-middle, all signed half-assignments, per-residue minimum weight',
                    source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    summaries=summary)
    (out / 'signed_relations_summary.json').write_text(json.dumps(metadata, indent=2)+'\n')
    print(json.dumps({key: value for key, value in metadata.items() if key != 'summaries'}), flush=True)


if __name__ == '__main__':
    main()
