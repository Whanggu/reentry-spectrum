"""Revision analyses (reviewer points 3, 4): alternative null models and graph coarse-graining.

Nulls, each compared with the observed graph on the same metrics as reentry_v2.metrics:
  degree  : directed degree-preserving swaps, weights travel with edges (out-strength kept, in-strength not) [original]
  strength: swaps only between edges of equal weight (exact in/out strength for integer weights; 50 weight
            classes for continuous weights)
  wperm   : observed topology kept, weights randomly permuted across edges (tests weight placement alone)
Binary analysis: all metrics on the unweighted graph with degree nulls.
Coarse-graining: neurons merged into cell classes / types / home neuropils (FlyWire) / type x 100-um bins
(MICrONS); weights summed, within-group edges dropped.
"""
import sys, re, time, os
import numpy as np, pandas as pd, scipy.sparse as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reentry_v2 import metrics, rewire, rd, to_csr

rng = np.random.default_rng(7)
D = os.environ.get('DATA', 'data')


def load(folder, wcol, node_keep=None):
    e = rd(f'{D}/{folder}/edges.csv'); nd = rd(f'{D}/{folder}/nodes.csv')
    if node_keep is not None:
        ok = nd.loc[node_keep(nd), 'index'].values; e = e[e.source.isin(ok) & e.target.isin(ok)]
    e = e[e.source != e.target]
    return e, nd, wcol


def mat(e, wcol, lab_of=None):
    """Weighted adjacency; if lab_of (dict node index -> group label) given, aggregate to groups."""
    s = e.source.values; t = e.target.values; w = e[wcol].values.astype(float)
    if lab_of is not None:
        s = pd.Series(s).map(lab_of).values; t = pd.Series(t).map(lab_of).values
        ok = pd.notna(s) & pd.notna(t); s, t, w = s[ok], t[ok], w[ok]
        ok = s != t; s, t, w = s[ok], t[ok], w[ok]
    nodes = np.unique(np.r_[s, t]); idx = {v: i for i, v in enumerate(nodes)}
    return to_csr(pd.Series(s).map(idx).values, pd.Series(t).map(idx).values, w, len(nodes))


def strength_null(W, factor):
    """Degree- and strength-preserving null: directed double-edge swaps restricted to pairs of edges with the
    same weight class. Swapping (a->b, w), (c->d, w) to (a->d, w), (c->b, w) keeps every in- and out-degree and
    every in- and out-strength exactly when the class is a single weight value (integer synapse counts);
    continuous weights are binned into 50 quantile classes, so strengths are kept approximately."""
    C = W.tocoo(); src = C.row.astype(np.int64); dst = C.col.astype(np.int64); w = C.data.copy(); m = len(src); n = int(W.shape[0])
    u = np.unique(w)
    cls = np.searchsorted(u, w) if len(u) <= 200 else np.minimum((pd.Series(w).rank(pct=True).values * 50).astype(int), 49)
    groups = [np.flatnonzero(cls == c) for c in np.unique(cls)]
    gi = np.empty(m, int)
    for k, g in enumerate(groups): gi[g] = k
    E = set((src * n + dst).tolist())
    A = rng.integers(0, m, factor * m); Rr = rng.random(factor * m)
    for a, r in zip(A.tolist(), Rr.tolist()):
        g = groups[gi[a]]
        if len(g) < 2: continue
        b = int(g[int(r * len(g))])
        s1 = src[a]; t1 = dst[a]; s2 = src[b]; t2 = dst[b]
        if a == b or s1 == t2 or s2 == t1: continue
        k1 = int(s1) * n + int(t2); k2 = int(s2) * n + int(t1)
        if k1 in E or k2 in E: continue
        E.discard(int(s1) * n + int(t1)); E.discard(int(s2) * n + int(t2)); E.add(k1); E.add(k2)
        dst[a] = t2; dst[b] = t1
    return to_csr(src, dst, w, n)


def wperm_null(W):
    C = W.tocoo(); return sp.csr_matrix((rng.permutation(C.data), (C.row, C.col)), shape=W.shape)


KEYS = ('reciprocity', 'F0', 'back_frac')


def compare(label, level, W, n_null, factor, kinds=('degree', 'strength', 'wperm', 'binary')):
    t0 = time.time(); obs = metrics(W); rows = []
    B = (W > 0).astype(float).tocsr(); obsB = metrics(B) if 'binary' in kinds else None
    for kind in kinds:
        if kind == 'degree': nulls = [metrics(rewire(W, factor)) for _ in range(n_null)]; o = obs
        elif kind == 'strength': nulls = [metrics(strength_null(W, factor)) for _ in range(n_null)]; o = obs
        elif kind == 'wperm': nulls = [metrics(wperm_null(W)) for _ in range(n_null)]; o = obs
        else: nulls = [metrics(rewire(B, factor)) for _ in range(n_null)]; o = obsB
        N = pd.DataFrame(nulls); r = dict(system=label, level=level, null=kind, n=W.shape[0], m=W.nnz, n_null=n_null)
        for k in KEYS:
            mu, sd = N[k].mean(), N[k].std(ddof=1)
            r[k] = o[k]; r[k + '_null'] = mu; r[k + '_delta'] = o[k] - mu
            r[k + '_ratio'] = o[k] / mu if mu else np.nan; r[k + '_z'] = (o[k] - mu) / sd if sd > 0 else np.nan
        rows.append(r)
    print(f'{label} [{level}] n={W.shape[0]} m={W.nnz} {time.time()-t0:.0f}s', flush=True)
    for r in rows: print('   ', r['null'], 'F0 z=%.1f  back z=%.1f  F0 ratio=%.3f' % (r['F0_z'], r['back_frac_z'], r['F0_ratio']), flush=True)
    return rows


def celegans_class(name):
    n = re.sub(r'\d+$', '', str(name)); n = re.sub(r'(L|R)$', '', n) if len(n) > 2 else n
    return n


if __name__ == '__main__':
    part = sys.argv[1]; out = sys.argv[2]; rows = []
    neuron = lambda nd: ~nd.node_type.isin(['BODYWALL MUSCLES', 'OTHER END ORGANS'])
    if part == 'small':
        specs = [('C. elegans hermaphrodite', 'hermaphrodite_chemical_corrected', 'connectivity', neuron),
                 ('C. elegans male', 'male_chemical_corrected', 'connectivity', neuron),
                 ('Platynereis larva', 'platynereis_connectome/platynereis_connectome', 'weight', None),
                 ('Ciona larva', 'cintestinalis/cintestinalis', 'depth', None),
                 ('Drosophila larva', 'fly_larva', 'count', None),
                 ('Rat brain (areal)', 'rat_brain_bams/2013', 'strength', None)]
        for lab, folder, wcol, nk in specs:
            e, nd, wcol = load(folder, wcol, nk)
            rows += compare(lab, 'original', mat(e, wcol), 50, 10)
            pd.DataFrame(rows).to_csv(out, index=False)
            grp = None
            if 'elegans' in lab: grp = dict(zip(nd['index'], nd['name'].map(celegans_class)))
            elif 'Platynereis' in lab: grp = dict(zip(nd['index'], nd['celltype'].where(nd['celltype'].notna(), nd['name'])))
            elif 'Ciona' in lab: grp = dict(zip(nd['index'], nd['name'].str.replace(r'\d+$', '', regex=True)))
            elif 'Drosophila larva' in lab: grp = dict(zip(nd['index'], nd['cluster']))
            if grp is not None:
                rows += compare(lab, 'cell class/cluster', mat(e, wcol, grp), 50, 10, kinds=('degree', 'strength'))
                pd.DataFrame(rows).to_csv(out, index=False)
        e = rd(f'{D}/macaque_markov/flne/edges.csv'); inj = np.unique(e.target.values)
        e = e[e.source.isin(inj) & e.target.isin(inj) & (e.source != e.target)]
        rows += compare('Macaque cortex (areal)', 'original', mat(e, 'flne'), 50, 10)
        pd.DataFrame(rows).to_csv(out, index=False)
    elif part == 'flywire':
        e, nd, wcol = load('flywire/min5', 'weight')
        rows += compare('Drosophila adult (FlyWire)', 'original', mat(e, wcol), 5, 3, kinds=('strength', 'binary'))
        pd.DataFrame(rows).to_csv(out, index=False)
        ct = nd['cell_type'].where(nd['cell_type'].notna(), 'id' + nd['index'].astype(str))
        rows += compare('Drosophila adult (FlyWire)', 'cell type (untyped kept)', mat(e, wcol, dict(zip(nd['index'], ct))), 10, 5, kinds=('degree', 'strength'))
        pd.DataFrame(rows).to_csv(out, index=False)
        # home neuropil = neuropil receiving most of the neuron's input synapses (dendritic territory)
        inp = e.groupby(['target', 'neuropil'])[wcol].sum().reset_index().sort_values(wcol).drop_duplicates('target', keep='last')
        home = dict(zip(inp.target, inp.neuropil))
        rows += compare('Drosophila adult (FlyWire)', 'home neuropil (areal)', mat(e, wcol, home), 50, 10, kinds=('degree', 'strength'))
        pd.DataFrame(rows).to_csv(out, index=False)
    elif part == 'microns':
        e, nd, wcol = load('microns_mm3/v1412', 'weight')
        rows += compare('Mouse V1 (MICrONS)', 'original', mat(e, wcol), 5, 3, kinds=('strength', 'binary'))
        pd.DataFrame(rows).to_csv(out, index=False)
        rows += compare('Mouse V1 (MICrONS)', 'cell type', mat(e, wcol, dict(zip(nd['index'], nd['cell_type']))), 50, 10, kinds=('degree', 'strength'))
        pd.DataFrame(rows).to_csv(out, index=False)
        xb = (nd['x'] // 100).astype(int).astype(str)
        rows += compare('Mouse V1 (MICrONS)', 'cell type x 100-um bin', mat(e, wcol, dict(zip(nd['index'], nd['cell_type'] + '_' + xb))), 20, 10, kinds=('degree', 'strength'))
        pd.DataFrame(rows).to_csv(out, index=False)
    print(pd.DataFrame(rows)[['system', 'level', 'null', 'n', 'F0_z', 'back_frac_z', 'reciprocity_z']].round(2).to_string())
