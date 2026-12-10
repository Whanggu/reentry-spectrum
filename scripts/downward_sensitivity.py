"""Sensitivity of the downward-spread ratio (observed/null) to gain g and horizon T, small connectomes."""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connectome_downward as cd
from reentry_v2 import build, SYSTEMS, rd, to_csr, rewire
D = sys.argv[1]; out = sys.argv[2]; rows = []
sy = [s for s in SYSTEMS if 'FlyWire' not in s[0] and 'MICrONS' not in s[0]]
mats = [(s[0], build(D, s[3], s[4], s[5], s[6])) for s in sy]
e = rd(f'{D}/macaque_markov/flne/edges.csv'); inj = np.unique(e.target.values)
e = e[e.source.isin(inj) & e.target.isin(inj) & (e.source != e.target)]; idx = {v: i for i, v in enumerate(inj)}
mats.append(('Macaque cortex 29 areas (Markov FLNe)', to_csr(e.source.map(idx).values, e.target.map(idx).values, e.flne.values, len(inj))))
for lab, W in mats:
    nulls = [rewire(W, 10) for _ in range(5)]
    for g in (0.5, 0.9, 0.99):
        for T in (5, 10, 20):
            ns = 8 if W.shape[0] < 50 else 100
            obs = cd.downward(W, n_src=ns, T=T, g=g)[0]
            nul = np.mean([cd.downward(N, n_src=ns, T=T, g=g)[0] for N in nulls])
            rows.append(dict(system=lab, g=g, T=T, down=obs, null=nul, ratio=obs / nul))
    print(lab, flush=True); pd.DataFrame(rows).to_csv(out, index=False)
df = pd.DataFrame(rows); print(df.pivot_table(index='system', columns=['g', 'T'], values='ratio').round(2).to_string())
