#!/usr/bin/env python3
"""Reproduce the statistical-audit figure from the saved numerical data."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    directory = Path(__file__).parent
    raw = directory/'parity_statistical_audit_raw.csv'
    summary = directory/'parity_statistical_audit_summary.json'
    metadata = json.loads(summary.read_text())
    beta = np.array([float(row['beta']) for row in csv.DictReader(raw.open())])
    group_size = metadata['independent_groups']['size']
    groups = len(beta)//group_size
    medians = np.median(beta[:groups*group_size].reshape(groups,group_size),axis=1)
    original_mean = metadata['original']['beta']['mean']
    original_median = metadata['original']['beta']['median']
    mu_bound = metadata['rigorous_mean_bias_bracket']['upper']
    overflow_threshold = 0.15
    overflow = int(np.count_nonzero(beta >= overflow_threshold))

    plt.rcParams.update({
        'font.family':'DejaVu Sans', 'font.size':10,
        'axes.spines.top':False, 'axes.spines.right':False,
        'svg.hashsalt':'dcp-parity-statistical-audit-v1',
        'axes.titlesize':12, 'axes.labelsize':11,
    })
    fig,axes = plt.subplots(1,2,figsize=(13.6,6.1))
    fig.subplots_adjust(left=.075,right=.975,bottom=.22,top=.79,wspace=.24)
    fig.suptitle('Parity-bias audit: n = 16, m = 12',fontsize=18,fontweight='bold',y=.95)
    blue,red,orange,black='#2468a2','#b63a33','#bd7a12','#333333'

    ax=axes[0]
    edges=np.linspace(0,overflow_threshold,31)
    counts,_=np.histogram(beta[beta<overflow_threshold],bins=edges)
    centers=(edges[:-1]+edges[1:])/2
    ax.bar(centers,counts/len(beta),width=.0045,color=blue,alpha=.72)
    ax.bar(.155,overflow/len(beta),width=.006,color='#7d8790',alpha=.8)
    ax.axvline(mu_bound,color=orange,lw=2,ls='--',label=r'Upper bound on population mean $E[\beta]$')
    ax.axvline(beta.mean(),color=black,lw=1.6,ls=':',label='Mean of 20,000 new instances')
    ax.axvline(original_mean,color=red,lw=1.8,label='Mean of the original 20 instances')
    ax.set_title('A  Distribution of individual-instance bias',loc='left',pad=14)
    ax.set_xlabel(r'Parity bias $\beta$; final bin aggregates $\beta\geq0.15$')
    ax.set_ylabel('Fraction of instances')
    ax.set_xlim(-.003,.161)
    ax.set_xticks([0,.025,.05,.075,.1,.125,.155],
                  ['0','.025','.05','.075','.10','.125','≥ .15'])
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    ax.set_axisbelow(True);ax.grid(axis='y',color='#d9dfe5',lw=.8)
    ax.legend(loc='upper right',fontsize=8.2,framealpha=.97)
    ax.text(.98,.65,f'Overflow bin: {overflow}/{len(beta):,} instances',
            transform=ax.transAxes,ha='right',va='top',fontsize=9,color='#555555')

    ax=axes[1]
    edges=np.linspace(0,.05,26)
    counts,_=np.histogram(medians,bins=edges)
    ax.bar((edges[:-1]+edges[1:])/2,counts/groups,width=.0018,color=blue,alpha=.72)
    ax.axvspan(original_median,.05,color=red,alpha=.07)
    ax.axvline(original_median,color=red,lw=1.8,label='Median of the original 20 instances')
    ax.axvline(np.median(beta),color=black,lw=1.6,ls=':',label='Median of all 20,000 new instances')
    ax.set_title('B  Medians of 1,000 disjoint groups of 20',loc='left',pad=14)
    ax.set_xlabel('Group median of parity bias')
    ax.set_ylabel('Fraction of groups')
    ax.set_xlim(0,.05)
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    ax.set_axisbelow(True);ax.grid(axis='y',color='#d9dfe5',lw=.8)
    ax.legend(loc='upper right',fontsize=8.2,framealpha=.97)
    count=metadata['independent_groups']['median_at_least_original_count']
    ax.text(.98,.65,f'{count}/{groups:,} group medians ≥ original\n'
            f'Empirical frequency: {100*count/groups:.1f}%',
            transform=ax.transAxes,ha='right',va='top',fontsize=9,color='#555555')

    fig.text(.075,.115,'Independent Boolean enumeration; 20,000 instances; seed 2026120603.',fontsize=10)
    fig.text(.075,.072,'The upper bound concerns the population mean, not a sample median. '
             'Group-tail frequencies are exploratory comparisons.',fontsize=9.6,color='#555555')
    outputs={}
    stem='statistical_audit_distribution'
    png=directory/(stem+'.png')
    svg=directory/(stem+'.svg')
    fig.savefig(png,dpi=180,metadata={
        'Title':'Parity-bias statistical audit',
        'Description':'English-language comparison of individual parity biases and medians of disjoint groups of twenty.'})
    fig.savefig(svg,metadata={'Date':None,'Title':'Parity-bias statistical audit',
                              'Description':'Individual biases and group medians; the bound applies only to the population mean.'})
    plt.close(fig)
    for path in (png,svg):outputs[path.name]=sha256(path)
    report=dict(matplotlib_version=matplotlib.__version__,numpy_version=np.__version__,
                source_sha256=sha256(Path(__file__)),
                input_sha256={raw.name:sha256(raw),summary.name:sha256(summary)},
                output_sha256=outputs,
                overflow_bin=dict(threshold=overflow_threshold,count=overflow,total=len(beta)),
                interpretation='The upper bound is on the population mean of beta; it is not a bound on a sample median.',
                dimensions_pixels=[2448,1098])
    (directory/'statistical_audit_figures_metadata.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
