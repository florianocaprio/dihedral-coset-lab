#!/usr/bin/env python3
"""Exhaustive exact-rational checks of the pair-count moment identities.

Every label vector is enumerated for each small (n, m) case. This is an
independent finite check, not a substitute for the general proofs.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path


def encode(value: Fraction) -> dict:
    return {"numerator": value.numerator, "denominator": value.denominator}


def verify_case(n: int, m: int) -> dict:
    modulus, size = 1 << n, 1 << m
    all_bits = list(itertools.product((0, 1), repeat=m))
    total_pairs = total_pairs_squared = total_triples = cases = 0
    for labels in itertools.product(range(modulus), repeat=m):
        counts = [0] * modulus
        for bits in all_bits:
            residue = sum(k * bit for k, bit in zip(labels, bits)) % modulus
            counts[residue] += 1
        pairs = triples = 0
        for u in range(modulus // 2):
            a, b = counts[u], counts[u + modulus // 2]
            pairs += a * b
            triples += a * b * (a + b - 2)
        total_pairs += pairs
        total_pairs_squared += pairs * pairs
        total_triples += triples
        cases += 1

    measured_mean = Fraction(total_pairs, cases * size)
    measured_second = Fraction(total_pairs_squared, cases * size * size)
    measured_variance = measured_second - measured_mean * measured_mean
    measured_triples = Fraction(total_triples, cases)

    expected_mean = Fraction(size - 1, 2 * modulus)
    a_term = Fraction(3, 2) ** m - 1
    expected_variance = a_term / (2 * modulus) + (
        Fraction(size - 1, 4) - a_term
    ) / (modulus * modulus)
    expected_triples = Fraction(size * (size - 1) * (size - 2), modulus**2)

    assert measured_mean == expected_mean
    assert measured_variance == expected_variance
    assert measured_triples == expected_triples
    return {
        "n": n,
        "m": m,
        "label_vectors_exhausted": cases,
        "exact_mean_Z": encode(measured_mean),
        "exact_variance_Z": encode(measured_variance),
        "exact_mean_ordered_collision_triples": encode(measured_triples),
        "all_identities_match": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("moment_identity_checks.json"),
    )
    args = parser.parse_args()
    results = [verify_case(n, m) for n in (1, 2, 3) for m in (1, 2, 3, 4)]
    payload = {
        "method": "exhaustive Boolean and label enumeration; exact Python integers and Fractions",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "parameter_settings": len(results),
        "total_label_vectors": sum(row["label_vectors_exhausted"] for row in results),
        "results": results,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({key: value for key, value in payload.items() if key != "results"}))


if __name__ == "__main__":
    main()
