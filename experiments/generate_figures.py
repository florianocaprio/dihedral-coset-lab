#!/usr/bin/env python3
"""Reproduce the two-panel scientific figure from saved experiment summaries."""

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
    relations = json.loads(relation_path.read_text())
    parity = json.loads(parity_path.read_text())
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
    fig, axes = plt.subplots(1, 2, figsize=(12.2, 6.2))
    fig.subplots_adjust(left=0.075, right=0.98, bottom=0.24, top=0.83, wspace=0.25)
    fig.suptitle('DCP: disponibilità delle relazioni e informazione sulla parità',
                 fontsize=15, fontweight='bold', y=0.965)

    ax = axes[0]
    max_support = max(item['m'] for item in relation_rows)
    support = np.arange(max_support + 1)
    for color, item in zip(colors, relation_rows):
        histogram = item['support_histogram']
        cdf = [sum(histogram.get(str(j), 0) for j in range(1, r + 1))/item['trials']
               for r in support]
        ax.step(support, cdf, where='post', linewidth=2, color=color,
                label=f"m = {item['m']}  ({item['found']}/{item['trials']} con relazione)")
    ax.set(title='A  Supporto minimo delle relazioni, n = 24',
           xlabel='Supporto massimo r', ylabel=r'Frequenza empirica $P(r_{\min}\leq r)$',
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
                label=f'n = {n}')
    ax.set(title='B  Accuratezza ottimale sulla parità',
           xlabel='Numero di campioni di fase m',
           ylabel=r'$P_{\mathrm{opt}}=1/2+\beta$',
           xlim=(min(parity['m_values'])-0.5, max(parity['m_values'])+0.5),
           ylim=(0.475, 1.025))
    ax.set_xticks(sorted(parity['m_values']))
    ax.set_yticks(np.linspace(0.5, 1, 6))
    ax.grid(True, color='#d7dce1', linewidth=0.6)
    ax.legend(loc='lower right', frameon=True, framealpha=0.95)

    fig.text(0.075, 0.145,
             f'A: {relation_trials} istanze per m; i casi senza relazione restano nel denominatore.',
             fontsize=10)
    fig.text(0.075, 0.105,
             f'B: {parity_trials} istanze per (n, m); linee = mediane, bande = min–max osservati, non intervalli di confidenza.',
             fontsize=10)
    fig.text(0.075, 0.065,
             'Etichette uniformi indipendenti. Il valore ottimale è informativo: non include il costo di realizzare la misura.',
             fontsize=10, color='#444444')
    title = 'DCP: signed modular relations and optimal parity information'
    description = ('Panel A: unconditional empirical CDF of minimum signed support at n=24. '
                   'Panel B: median optimal parity success; bands show observed minima and maxima, '
                   'not confidence intervals. These computations do not implement an efficient measurement.')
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
                                  parity_path.name:sha256(parity_path)},
                    output_sha256={png.name:sha256(png), svg.name:sha256(svg)},
                    band_semantics='observed minimum and maximum across finite trials; not confidence intervals',
                    png_size_pixels=[2440, 1240])
    (folder / 'figures_metadata.json').write_text(json.dumps(metadata, indent=2)+'\n')
    print(json.dumps(metadata, indent=2))


if __name__ == '__main__':
    main()
