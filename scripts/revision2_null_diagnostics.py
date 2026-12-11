"""Second-round revision: diagnostics for the degree- and strength-preserving nulls.

For each network: attempted and accepted swaps, acceptance rate, fraction of original directed edges still present,
in/out-strength preservation error, and convergence of F0 (trophic incoherence) with the number of attempted swaps
(expressed as multiples of the edge count m). Weights are never altered: they move with their edge (degree null) or are
exchanged only between edges of the same weight class (strength null).
"""
import sys, time, os
import numpy as np, pandas as pd, scipy.sparse as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reentry_v2 import trophic, to_csr, rd
from scipy.sparse.csgraph import connected_components
from revision_nulls_coarse import load, mat

rng = np.random.default_rng(11)


def F0_of(src, dst, w, n):
    W = to_csr(src, dst, w, n); B = (W > 0)
    _, wl = connected_components(B, directed=True, connection='weak')
    keep = np.flatnonzero(wl == np.bincount(wl).argmax())
    return trophic(W[keep][:, keep])[0]


def run_null(W, kind, checkpoints, nclass=50):
    C = W.tocoo(); src = C.row.astype(np.int64); dst = C.col.astype(np.int64); w = C.data.copy(); m = len(src); n = int(W.shape[0])
    s_out0 = np.bincount(src, w, n); s_in0 = np.bincount(dst, w, n)
    orig = set((src * n + dst).tolist())
    if kind == 'strength':
        u = np.unique(w)
        cls = np.searchsorted(u, w) if len(u) <= 200 else np.minimum((pd.Series(w).rank(pct=True).values * nclass).astype(int), nclass - 1)
        groups = [np.flatnonzero(cls == c) for c in np.unique(cls)]
        gi = np.empty(m, int)
        for k, g in enumerate(groups): gi[g] = k
        exact = len(u) <= 200
    else:
        exact = True
    E = set(orig); total = int(max(checkpoints) * m)
    A = rng.integers(0, m, total); R = rng.random(total); Bb = rng.integers(0, m, total)
    acc = 0; out = []; cps = sorted(int(c * m) for c in checkpoints); ci = 0
    out.append(dict(swaps_per_edge=0.0, F0=F0_of(src, dst, w, n), accepted=0, overlap=1.0))
    for it in range(total):
        a = int(A[it])
        if kind == 'strength':
            g = groups[gi[a]]
            b = int(g[int(R[it] * len(g))]) if len(g) >= 2 else a
        else:
            b = int(Bb[it])
        if a != b:
            s1 = src[a]; t1 = dst[a]; s2 = src[b]; t2 = dst[b]
            if not (s1 == t2 or s2 == t1):
                k1 = int(s1) * n + int(t2); k2 = int(s2) * n + int(t1)
                if k1 not in E and k2 not in E:
                    E.discard(int(s1) * n + int(t1)); E.discard(int(s2) * n + int(t2)); E.add(k1); E.add(k2)
                    dst[a] = t2; dst[b] = t1; acc += 1
        if ci < len(cps) and it + 1 == cps[ci]:
            ov = len(orig & set((src * n + dst).tolist())) / m
            out.append(dict(swaps_per_edge=(it + 1) / m, F0=F0_of(src, dst, w, n), accepted=acc, overlap=ov)); ci += 1
    s_out = np.bincount(src, w, n); s_in = np.bincount(dst, w, n)
    def relerr(a, b):
        ok = b > 0; e = np.abs(a[ok] - b[ok]) / b[ok]; return float(np.median(e)), float(e.max())
    mi, Mi = relerr(s_in, s_in0); mo, Mo = relerr(s_out, s_out0)
    summ = dict(attempted=total, accepted=acc, acceptance=acc / total, overlap_final=out[-1]['overlap'],
                instr_med_err=mi, instr_max_err=Mi, outstr_med_err=mo, outstr_max_err=Mo, exact_classes=exact,
                n_weight_values=len(np.unique(w)))
    return summ, out


if __name__ == '__main__':
    part = sys.argv[1]
    neuron = lambda nd: ~nd.node_type.isin(['BODYWALL MUSCLES', 'OTHER END ORGANS'])
    nets = []
    if part == 'small':
        for lab, folder, wcol, nk in [('C. elegans hermaphrodite', 'hermaphrodite_chemical_corrected', 'connectivity', neuron),
                                      ('C. elegans male', 'male_chemical_corrected', 'connectivity', neuron),
                                      ('Platynereis larva', 'platynereis_connectome/platynereis_connectome', 'weight', None),
                                      ('Ciona larva', 'cintestinalis/cintestinalis', 'depth', None),
                                      ('Drosophila larva', 'fly_larva', 'count', None),
                                      ('Rat brain (areal)', 'rat_brain_bams/2013', 'strength', None)]:
            e, nd, wc = load(folder, wcol, nk); nets.append((lab, mat(e, wc)))
        e = rd(os.path.join(os.environ.get('DATA', 'data'), 'macaque_markov/flne/edges.csv')); inj = np.unique(e.target.values)
        e = e[e.source.isin(inj) & e.target.isin(inj) & (e.source != e.target)]
        nets.append(('Macaque cortex (areal)', mat(e, 'flne')))
        cps = [0.25, 0.5, 1, 2, 3, 5, 10, 20]; reps = 3
    elif part == 'coarse':
        import re
        from revision_nulls_coarse import celegans_class
        for lab, folder, wcol, nk in [('C. elegans hermaphrodite', 'hermaphrodite_chemical_corrected', 'connectivity', neuron),
                                      ('C. elegans male', 'male_chemical_corrected', 'connectivity', neuron),
                                      ('Platynereis larva', 'platynereis_connectome/platynereis_connectome', 'weight', None),
                                      ('Ciona larva', 'cintestinalis/cintestinalis', 'depth', None),
                                      ('Drosophila larva', 'fly_larva', 'count', None)]:
            e, nd, wc = load(folder, wcol, nk)
            if 'elegans' in lab: grp = dict(zip(nd['index'], nd['name'].map(celegans_class)))
            elif 'Platynereis' in lab: grp = dict(zip(nd['index'], nd['celltype'].where(nd['celltype'].notna(), nd['name'])))
            elif 'Ciona' in lab: grp = dict(zip(nd['index'], nd['name'].str.replace(r'\d+$', '', regex=True)))
            else: grp = dict(zip(nd['index'], nd['cluster']))
            nets.append((lab + ' [class]', mat(e, wc, grp)))
        e, nd, wc = load('flywire/min5', 'weight')
        inp = e.groupby(['target', 'neuropil'])[wc].sum().reset_index().sort_values(wc).drop_duplicates('target', keep='last')
        nets.append(('Drosophila adult (FlyWire) [home neuropil]', mat(e, wc, dict(zip(inp.target, inp.neuropil)))))
        e, nd, wc = load('microns_mm3/v1412', 'weight'); xb = (nd['x'] // 100).astype(int).astype(str)
        nets.append(('Mouse V1 (MICrONS) [type x 100-um bin]', mat(e, wc, dict(zip(nd['index'], nd['cell_type'] + '_' + xb)))))
        cps = [0.25, 0.5, 1, 2, 3, 5, 10, 20]; reps = 3
    else:
        folder = {'flywire': 'flywire/min5', 'microns': 'microns_mm3/v1412'}[part]
        e, nd, wc = load(folder, 'weight'); nets.append(({'flywire': 'Drosophila adult (FlyWire)', 'microns': 'Mouse V1 (MICrONS)'}[part], mat(e, wc)))
        cps = [0.25, 0.5, 1, 2, 3]; reps = 1
    S = []; T = []
    for lab, W in nets:
        for kind in ('degree', 'strength'):
            for r in range(reps):
                t0 = time.time(); s, tr = run_null(W, kind, cps)
                S.append(dict(system=lab, null=kind, rep=r, n=W.shape[0], m=W.nnz, **s))
                for x in tr: T.append(dict(system=lab, null=kind, rep=r, **x))
                print(lab, kind, r, f"acc={s['acceptance']:.3f} overlap={s['overlap_final']:.3f} instr_max={s['instr_max_err']:.3g} {time.time()-t0:.0f}s", flush=True)
                pd.DataFrame(S).to_csv(f'results/null_diag_summary_{part}.csv', index=False)
                pd.DataFrame(T).to_csv(f'results/null_diag_trace_{part}.csv', index=False)
