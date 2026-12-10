"""Perturbation analogue on connectomes: how much of a perturbation's response returns *down* the hierarchy?

Linear dynamics x(t+1) = A x(t), A = g * W^T / rho(W) (signal flows pre -> post), g = 0.9 (subcritical).
Perturb a single node s in the top quartile of trophic level; response energy E_i = sum_t x_i(t)^2, t = 1..T.
Downward fraction D = sum_{i: h_i < h_s} E_i / sum_{i != s} E_i  (any node below the source's trophic level; v2, replaces the h_s - 1 cut that left few nodes in small areal graphs).
Same quantity for a transformer under teacher forcing is exactly 0 (see llm_reentry.py).
"""
import sys
import numpy as np, pandas as pd, scipy.sparse as sp, scipy.sparse.linalg as spla
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from reentry_v2 import build, SYSTEMS, rd, to_csr, rewire

rng = np.random.default_rng(1)


def levels(W):
    s_in = np.asarray(W.sum(0)).ravel(); s_out = np.asarray(W.sum(1)).ravel(); u = s_in + s_out; v = s_in - s_out
    L = (sp.diags(u) - W - W.T).tocsr(); M = sp.diags(1 / np.maximum(u, 1e-12))
    h, _ = spla.cg(L + 1e-9 * sp.eye(L.shape[0]), v, M=M, rtol=1e-10, maxiter=50000)
    return h - h.min()


def downward(W, n_src=100, T=10, g=0.9):
    W = W.tocsr().astype(float)
    rho = abs(spla.eigs(W, k=1, which='LM', return_eigenvectors=False, maxiter=20000, tol=1e-6)[0])
    A = (g / rho) * W.T.tocsr()
    h = levels(W)
    top = np.flatnonzero(h >= np.quantile(h, 0.75)); src = rng.choice(top, min(n_src, len(top)), replace=False)
    D = []
    for s in src:
        x = np.zeros(W.shape[0]); x[s] = 1.0; E = np.zeros_like(x)
        for _ in range(T):
            x = A @ x; E += x ** 2
        E[s] = 0
        tot = E.sum()
        D.append(E[h < h[s]].sum() / tot if tot > 0 else np.nan)  # any node below the source's trophic level
    return np.nanmean(D), np.nanstd(D)


if __name__ == '__main__':
    D = sys.argv[1]; out = sys.argv[2]; n_null = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    rows = []
    for lab, clade, res, folder, wcol, nk, ef, nn, fac in SYSTEMS:
        W = build(D, folder, wcol, nk, ef)
        big = W.shape[0] > 20000
        d, sd = downward(W)
        nulls = [downward(rewire(W, fac))[0] for _ in range(3 if big else n_null)]
        rows.append(dict(system=lab, clade=clade, resolution=res, down_frac=d, down_sd=sd,
                         down_null=np.mean(nulls), down_null_sd=np.std(nulls, ddof=1)))
        print(rows[-1], flush=True); pd.DataFrame(rows).to_csv(out, index=False)
    e = rd(f'{D}/macaque_markov/flne/edges.csv'); inj = np.unique(e.target.values)
    e = e[e.source.isin(inj) & e.target.isin(inj) & (e.source != e.target)]; idx = {v: i for i, v in enumerate(inj)}
    W = to_csr(e.source.map(idx).values, e.target.map(idx).values, e.flne.values, len(inj))
    d, sd = downward(W, n_src=8); nulls = [downward(rewire(W, 10), n_src=8)[0] for _ in range(n_null)]
    rows.append(dict(system='Macaque cortex 29 areas (Markov FLNe)', clade='Chordata (Mammalia)', resolution='areal',
                     down_frac=d, down_sd=sd, down_null=np.mean(nulls), down_null_sd=np.std(nulls, ddof=1)))
    pd.DataFrame(rows).to_csv(out, index=False); print(pd.DataFrame(rows).round(4).to_string())
