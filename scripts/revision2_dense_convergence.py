"""Second-round revision: long-run convergence of degree- and strength-preserving nulls for the dense, areal-scale
graphs (rat, macaque, FlyWire home neuropils, MICrONS type x bin, Drosophila larva clusters), where swap acceptance is
low. Records null F0 and edge overlap up to 200 attempted swaps per edge (5 replicates)."""
import sys, os
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reentry_v2 import rd
from revision_nulls_coarse import load, mat
from revision2_null_diagnostics import run_null

nets = []
e, nd, wc = load('rat_brain_bams/2013', 'strength'); nets.append(('Rat brain (areal)', mat(e, wc)))
e = rd(os.path.join(os.environ.get('DATA', 'data'), 'macaque_markov/flne/edges.csv')); inj = np.unique(e.target.values)
e = e[e.source.isin(inj) & e.target.isin(inj) & (e.source != e.target)]; nets.append(('Macaque cortex (areal)', mat(e, 'flne')))
e, nd, wc = load('fly_larva', 'count'); nets.append(('Drosophila larva [clusters]', mat(e, wc, dict(zip(nd['index'], nd['cluster'])))))
e, nd, wc = load('flywire/min5', 'weight')
inp = e.groupby(['target', 'neuropil'])[wc].sum().reset_index().sort_values(wc).drop_duplicates('target', keep='last')
nets.append(('Drosophila adult (FlyWire) [home neuropil]', mat(e, wc, dict(zip(inp.target, inp.neuropil)))))
e, nd, wc = load('microns_mm3/v1412', 'weight'); xb = (nd['x'] // 100).astype(int).astype(str)
nets.append(('Mouse V1 (MICrONS) [type x 100-um bin]', mat(e, wc, dict(zip(nd['index'], nd['cell_type'] + '_' + xb)))))
S = []; T = []
for lab, W in nets:
    for kind in ('degree', 'strength'):
        for r in range(5):
            s, tr = run_null(W, kind, [10, 20, 50, 100, 200])
            S.append(dict(system=lab, null=kind, rep=r, **s))
            for x in tr: T.append(dict(system=lab, null=kind, rep=r, **x))
            print(lab, kind, r, round(s['overlap_final'], 3), round(tr[-1]['F0'], 4), flush=True)
            pd.DataFrame(S).to_csv('results/dense_conv_summary.csv', index=False); pd.DataFrame(T).to_csv('results/dense_conv_trace.csv', index=False)
