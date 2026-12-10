"""Sensitivity analyses for the reentry metrics (same metrics and null as reentry_v2.py)."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from reentry_v2 import build, run, rd, to_csr
D = sys.argv[1]; out = sys.argv[2]
neur = lambda nd: ~nd.node_type.isin(['BODYWALL MUSCLES', 'OTHER END ORGANS'])
def thr(W, t):
    W = W.copy(); W.data[W.data < t] = 0; W.eliminate_zeros()
    keep = np.flatnonzero((np.asarray(W.sum(0)).ravel() + np.asarray(W.sum(1)).ravel()) > 0)
    return W[keep][:, keep].tocsr()
V = [
 ('C. elegans herm: incl. muscles & end organs', lambda: build(D, 'hermaphrodite_chemical_corrected', 'connectivity'), 20, 10),
 ('C. elegans herm: synapse counts (no extrapolation)', lambda: build(D, 'hermaphrodite_chemical_synapse', 'synapses', neur), 20, 10),
 ('C. elegans herm: >=2 sections', lambda: thr(build(D, 'hermaphrodite_chemical_corrected', 'connectivity', neur), 2), 20, 10),
 ('Drosophila larva: axo-dendritic only', lambda: build(D, 'fly_larva', 'count', edge_filter=lambda e: e.etype == 'ad'), 20, 10),
 ('Drosophila larva: >=2 synapses', lambda: thr(build(D, 'fly_larva', 'count'), 2), 20, 10),
 ('Platynereis: >=2 synapses', lambda: thr(build(D, 'platynereis_connectome/platynereis_connectome', 'weight'), 2), 20, 10),
 ('Rat BAMS: strength >=4 (moderate+)', lambda: thr(build(D, 'rat_brain_bams/2013', 'strength'), 4), 20, 10),
 ('FlyWire: >=10 synapses', lambda: thr(build(D, 'flywire/min5', 'weight'), 10), 5, 3),
 ('MICrONS: >=2 synapses', lambda: thr(build(D, 'microns_mm3/v1412', 'weight'), 2), 5, 3),
]
rows = []
for lab, f, nn, fac in V:
    W = f(); print('running', lab, W.shape[0], W.nnz, flush=True)
    rows.append(run(lab, W, nn, fac)); pd.DataFrame(rows).to_csv(out, index=False)
e = rd(f'{D}/macaque_markov/flne/edges.csv'); inj = np.unique(e.target.values)
e = e[e.source.isin(inj) & e.target.isin(inj) & (e.source != e.target) & (e.flne >= 1e-4)]; idx = {v: i for i, v in enumerate(inj)}
W = to_csr(e.source.map(idx).values, e.target.map(idx).values, e.flne.values, len(inj))
rows.append(run('Macaque: FLNe >= 1e-4', W, 100, 10)); pd.DataFrame(rows).to_csv(out, index=False)
print(pd.DataFrame(rows)[['system','n','m','reciprocity','reciprocity_z','F0','F0_z','back_frac_z']].round(3).to_string())
