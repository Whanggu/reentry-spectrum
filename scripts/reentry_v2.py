"""Reentry / feedback metrics on directed connectomes (scipy-only, scales to FlyWire).

Metrics (binary unless noted):
  reciprocity   fraction of directed edges i->j whose reverse j->i exists
  scc_frac      fraction of nodes in largest strongly connected component
  rho_norm      spectral radius of binary adjacency / mean degree (cycle density beyond what size implies; 0 for a DAG)
  F0            trophic incoherence (MacKay, Johnson & Sansom 2020), weighted, on largest WCC
  back_frac     weighted fraction of edges going laterally/backwards in trophic level (dh <= 0)
Null: directed degree-preserving edge swaps (in/out degree kept, weights travel with edges).
"""
import sys, time, json
import numpy as np, pandas as pd
import scipy.sparse as sp, scipy.sparse.linalg as spla
from scipy.sparse.csgraph import connected_components

rng = np.random.default_rng(0)


def to_csr(src, dst, w, n):
    A = sp.csr_matrix((w.astype(float), (src, dst)), shape=(n, n))
    A.sum_duplicates(); A.eliminate_zeros()
    return A


def trophic(W):
    s_in = np.asarray(W.sum(0)).ravel(); s_out = np.asarray(W.sum(1)).ravel()
    u = s_in + s_out; v = s_in - s_out
    L = (sp.diags(u) - W - W.T).tocsr()
    M = sp.diags(1.0 / np.maximum(u, 1e-12))
    h, info = spla.cg(L + 1e-9 * sp.eye(L.shape[0]), v, M=M, rtol=1e-10, maxiter=50000)
    if info != 0:
        h = spla.lsqr(L, v, atol=1e-10, btol=1e-10, iter_lim=50000)[0]
    h -= h.min()
    C = W.tocoo(); d = h[C.col] - h[C.row]
    F0 = float((C.data * (d - 1) ** 2).sum() / C.data.sum())
    back = float(C.data[d <= 0].sum() / C.data.sum())
    return F0, back


def metrics(W):
    n = W.shape[0]
    B = (W > 0).astype(float).tocsr(); m = B.nnz
    rec = B.multiply(B.T).nnz / m
    ncomp, lab = connected_components(B, directed=True, connection='strong')
    scc = np.bincount(lab).max() / n
    try:
        rho = float(abs(spla.eigs(B, k=1, which='LM', return_eigenvectors=False, maxiter=20000, tol=1e-6)[0]))
    except Exception:
        rho = float(max(abs(np.linalg.eigvals(B.toarray())))) if n < 3000 else np.nan
    if np.bincount(lab).max() == 1:
        rho = 0.0  # DAG: adjacency is nilpotent
    _, wl = connected_components(B, directed=True, connection='weak')
    keep = np.flatnonzero(wl == np.bincount(wl).argmax())
    F0, back = trophic(W[keep][:, keep])
    return dict(n=n, m=m, mean_deg=m / n, reciprocity=rec, scc_frac=scc,
                rho=rho, rho_norm=rho / (m / n), F0=F0, back_frac=back)


def rewire(W, factor=10):
    C = W.tocoo(); src = C.row.astype(np.int64); dst = C.col.astype(np.int64); w = C.data.copy(); m = len(src); n = int(W.shape[0])
    key = lambda s, t: int(s) * n + int(t)
    E = set((src.astype(np.int64) * n + dst).tolist())
    a_all = rng.integers(0, m, factor * m); b_all = rng.integers(0, m, factor * m)
    for a, b in zip(a_all.tolist(), b_all.tolist()):
        s1 = src[a]; t1 = dst[a]; s2 = src[b]; t2 = dst[b]
        if s1 == t2 or s2 == t1:
            continue
        k1 = key(s1, t2); k2 = key(s2, t1)
        if k1 in E or k2 in E:
            continue
        E.discard(key(s1, t1)); E.discard(key(s2, t2)); E.add(k1); E.add(k2)
        dst[a] = t2; dst[b] = t1
    return to_csr(src, dst, w, n)


def run(name, W, n_null, factor):
    t = time.time(); obs = metrics(W)
    nulls = pd.DataFrame([metrics(rewire(W, factor)) for _ in range(n_null)])
    out = {'system': name, **obs, 'n_null': n_null}
    for k in ('reciprocity', 'scc_frac', 'rho_norm', 'F0', 'back_frac'):
        mu, sd = nulls[k].mean(), nulls[k].std(ddof=1)
        out[k + '_null'] = mu; out[k + '_z'] = (obs[k] - mu) / sd if sd > 0 else np.nan
    print(f'{name}: done in {time.time()-t:.0f}s', flush=True)
    return out


def rd(path):
    d = pd.read_csv(path); d.columns = [c.strip('# ').strip() for c in d.columns]; return d


def build(D, folder, wcol, node_keep=None, edge_filter=None):
    e = rd(f'{D}/{folder}/edges.csv'); nd = rd(f'{D}/{folder}/nodes.csv')
    if edge_filter is not None: e = e[edge_filter(e)]
    if node_keep is not None:
        ok = nd.loc[node_keep(nd), 'index'].values
        e = e[e.source.isin(ok) & e.target.isin(ok)]
    e = e[e.source != e.target]
    nodes = np.unique(np.r_[e.source.values, e.target.values]); idx = {v: i for i, v in enumerate(nodes)}
    s = e.source.map(idx).values; t = e.target.map(idx).values
    return to_csr(s, t, e[wcol].values, len(nodes))


SYSTEMS = [
    # (label, phylum/clade, resolution, folder, weight col, node_keep, edge_filter, n_null, swap factor)
    ('C. elegans hermaphrodite', 'Nematoda', 'cellular', 'hermaphrodite_chemical_corrected', 'connectivity',
     lambda nd: ~nd.node_type.isin(['BODYWALL MUSCLES', 'OTHER END ORGANS']), None, 100, 10),
    ('C. elegans male', 'Nematoda', 'cellular', 'male_chemical_corrected', 'connectivity',
     lambda nd: ~nd.node_type.isin(['BODYWALL MUSCLES', 'OTHER END ORGANS']), None, 100, 10),
    ('Platynereis larva (whole body)', 'Annelida', 'cellular', 'platynereis_connectome/platynereis_connectome', 'weight', None, None, 100, 10),
    ('Ciona tadpole larva', 'Chordata (Tunicata)', 'cellular', 'cintestinalis/cintestinalis', 'depth', None, None, 100, 10),
    ('Drosophila larva brain', 'Arthropoda (Insecta)', 'cellular', 'fly_larva', 'count', None, None, 50, 10),
    ('Drosophila adult brain (FlyWire)', 'Arthropoda (Insecta)', 'cellular', 'flywire/min5', 'weight', None, None, 20, 3),
    ('Mouse V1 mm3 (MICrONS, proofread)', 'Chordata (Mammalia)', 'cellular', 'microns_mm3/v1412', 'weight', None, None, 20, 3),
    ('Rat whole brain (BAMS, areal)', 'Chordata (Mammalia)', 'areal', 'rat_brain_bams/2013', 'strength', None, None, 100, 10),
]

if __name__ == '__main__':
    D = sys.argv[1]; out = sys.argv[2]; only = sys.argv[3:] if len(sys.argv) > 3 else None
    rows = []
    for lab, clade, res, folder, wcol, nk, ef, nn, fac in SYSTEMS:
        if only and not any(o.lower() in lab.lower() for o in only):
            continue
        W = build(D, folder, wcol, nk, ef)
        print('running', lab, W.shape[0], W.nnz, flush=True)
        r = run(lab, W, nn, fac); r.update(clade=clade, resolution=res); rows.append(r)
        pd.DataFrame(rows).to_csv(out, index=False)
    # macaque: edge-complete 29x29 subgraph of injected areas
    if not only or any('macaque' in o.lower() for o in only):
        e = rd(f'{D}/macaque_markov/flne/edges.csv')
        inj = np.unique(e.target.values); e = e[e.source.isin(inj) & e.target.isin(inj) & (e.source != e.target)]
        idx = {v: i for i, v in enumerate(inj)}
        W = to_csr(e.source.map(idx).values, e.target.map(idx).values, e.flne.values, len(inj))
        print('running macaque', W.shape[0], W.nnz, flush=True)
        r = run('Macaque cortex 29 areas (Markov FLNe)', W, 100, 10); r.update(clade='Chordata (Mammalia)', resolution='areal'); rows.append(r)
        pd.DataFrame(rows).to_csv(out, index=False)
    pd.set_option('display.width', 250); pd.set_option('display.max_columns', 60)
    print(pd.DataFrame(rows).round(3).T)
