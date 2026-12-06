#!/usr/bin/env python3
"""Plot the exploratory grids and identify the separate 20,000-case audit."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    folder = Path(__file__).parent
    relation_path = folder / 'signed_relations_summary.json'
    parity_path = folder / 'parity_advantage_summary.json'
    audit_path = folder / 'parity_statistical_audit_summary.json'
    relations = json.loads(relation_path.read_text())
    parity = json.loads(parity_path.read_text())
    audit = json.loads(audit_path.read_text())
    relation_rows = sorted((item for item in relations['summaries'] if item['n'] == 24),
                           key=lambda item: item['m'])
    if not relation_rows:
        raise ValueError('The relation summary must include n=24')
    if len({item['trials'] for item in relation_rows}) != 1:
        raise ValueError('This figure expects one shared trial count for relation settings')
    if len({item['trials'] for item in parity['summaries']}) != 1:
        raise ValueError('This figure expects one shared trial count for parity settings')
    relation_trials = relation_rows[0]['trials']
    parity_trials = parity['summaries'][0]['trials']
    colors = ['#2166ac', '#d6604d', '#1b7837', '#762a83']
    plt.rcParams.update({
        'font.family': 'DejaVu Sans', 'font.size': 10,
        'axes.labelsize': 11, 'axes.titlesize': 12,
        'axes.spines.top': False, 'axes.spines.right': False,
        'axes.axisbelow': True, 'svg.fonttype': 'none',
        'svg.hashsalt': 'dcp-review-20261206',
    })
    fig, axes = plt.subplots(1, 2, figsize=(12.2, 6.6))
    fig.subplots_adjust(left=0.075, right=0.98, bottom=0.28, top=0.83, wspace=0.25)
    fig.suptitle('DCP: relation availability and parity information',
                 fontsize=15, fontweight='bold', y=0.965)

    ax = axes[0]
    max_support = max(item['m'] for item in relation_rows)
    support = np.arange(max_support + 1)
    for color, item in zip(colors, relation_rows):
        histogram = item['support_histogram']
        cdf = [sum(histogram.get(str(j), 0) for j in range(1, r + 1))/item['trials']
               for r in support]
        ax.step(support, cdf, where='post', linewidth=2, color=color,
                label=f"m = {item['m']}  ({item['found']}/{item['trials']} with a relation)")
    ax.set(title='A  Minimum relation support, n = 24',
           xlabel='Maximum support r', ylabel=r'Empirical frequency $P(r_{\min}\leq r)$',
           xlim=(0, max_support), ylim=(-0.025, 1.035))
    ax.set_xticks([0, 4, 8, 12, 16, 20, 22])
    ax.set_yticks(np.linspace(0, 1, 6))
    ax.grid(True, color='#d7dce1', linewidth=0.6)
    ax.legend(loc='lower right', frameon=True, framealpha=0.95, fontsize=9)

    ax = axes[1]
    for color, marker, n in zip(colors, ['o', 's', 'D'], sorted(parity['n_values'])):
        rows = sorted((item for item in parity['summaries'] if item['n'] == n),
                      key=lambda item: item['m'])
        m = np.array([item['m'] for item in rows])
        median = np.array([0.5 + item['median_bias'] for item in rows])
        minimum = np.array([0.5 + item['min_bias'] for item in rows])
        maximum = np.array([0.5 + item['max_bias'] for item in rows])
        ax.fill_between(m, minimum, maximum, color=color, alpha=0.14, linewidth=0)
        ax.plot(m, median, marker=marker, markersize=5, linewidth=2, color=color,
                label=f'Pilot n = {n}')
    audit_median = 0.5 + audit['independent_sample']['beta']['median']
    audit_zero = audit['independent_sample']['zero_bias']
    pilot_median = 0.5 + audit['original']['beta']['median']
    ax.plot(audit['m'], audit_median, marker='*', markersize=13,
            color='#111111', linestyle='none', zorder=6,
            label=f"Audit n = {audit['n']} ({audit['trials']:,} cases)")
    ax.annotate(f'Audit median: {100*audit_median:.3f}%\n'
                f"{audit_zero:,}/{audit['trials']:,} zero-bias cases ({100*audit_zero/audit['trials']:.1f}%)",
                xy=(audit['m'], audit_median), xytext=(8.5, 0.645),
                fontsize=8.5, ha='left', va='center', color='#222222',
                bbox=dict(boxstyle='round,pad=0.35', fc='white', ec='#b0b0b0', alpha=.95),
                arrowprops=dict(arrowstyle='->', color='#444444', lw=1.0))
    ax.set(title='B  Exploratory parity grid and audit',
           xlabel='Number of phase samples m',
           ylabel=r'$P_{\mathrm{opt}}=1/2+\beta$',
           xlim=(min(parity['m_values'])-0.5, max(parity['m_values'])+0.5),
           ylim=(0.475, 1.025))
    ax.set_xticks(sorted(parity['m_values']))
    ax.set_yticks(np.linspace(0.5, 1, 6))
    ax.grid(True, color='#d7dce1', linewidth=0.6)
    ax.legend(loc='lower right', frameon=True, framealpha=0.95, fontsize=8.5)

    fig.text(0.075, 0.19,
             f'A: {relation_trials} instances per m; instances without a relation remain in the denominator.',
             fontsize=10)
    fig.text(0.075, 0.15,
             f'B: pilot curves use {parity_trials} cases per (n, m); bands = observed min-max, not confidence intervals.',
             fontsize=10)
    fig.text(0.075, 0.11,
             f"Audit star: {audit['trials']:,} cases at n = {audit['n']}, m = {audit['m']}; pilot median there is {100*pilot_median:.3f}%.",
             fontsize=10)
    fig.text(0.075, 0.065,
             'Independent uniform labels. The optimum is information-theoretic and excludes the measurement implementation cost.',
             fontsize=10, color='#444444')
    title = 'DCP: signed modular relations and optimal parity information'
    description = ('Panel A: unconditional empirical CDF of minimum signed support at n=24. '
                   'Panel B: exploratory 20-case medians; bands show pilot minima and maxima, '
                   'not confidence intervals. The separate star marks the expanded audit '
                   f"at n={audit['n']},m={audit['m']} (median success {100*audit_median:.8f}%). "
                   'These computations do not implement an efficient measurement.')
    png = folder / 'dcp_relations_parity.png'
    svg = folder / 'dcp_relations_parity.svg'
    fig.savefig(png, dpi=200, facecolor='white',
                metadata={'Title': title, 'Description': description})
    fig.savefig(svg, facecolor='white',
                metadata={'Title': title, 'Description': description, 'Date': None,
                          'Creator': f'Matplotlib {matplotlib.__version__}'})
    plt.close(fig)
    metadata = dict(matplotlib_version=matplotlib.__version__, numpy_version=np.__version__,
                    source_sha256=sha256(Path(__file__)),
                    input_sha256={relation_path.name:sha256(relation_path),
                                  parity_path.name:sha256(parity_path),
                                  audit_path.name:sha256(audit_path)},
                    output_sha256={png.name:sha256(png), svg.name:sha256(svg)},
                    band_semantics='observed pilot minimum and maximum across 20 cases per setting; not confidence intervals',
                    audit_marker=dict(n=audit['n'],m=audit['m'],trials=audit['trials'],median_success=audit_median),
                    png_size_pixels=[2440, 1320])
    (folder / 'figures_metadata.json').write_text(json.dumps(metadata, indent=2)+'\n')
    print(json.dumps(metadata, indent=2))


if __name__ == '__main__':
    main()
