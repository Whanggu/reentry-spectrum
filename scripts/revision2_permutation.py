"""Exact one-sided permutation tests (second-round revision, point 7).
Statistic: Mann-Whitney U = number of (mammalian, non-mammalian) pairs in which the mammalian F0 ratio is larger.
p = share of all relabellings (same group sizes) with U >= observed. Species with two datasets (C. elegans
hermaphrodite and male; Drosophila larva and adult) are merged by the mean of their ratios; min and max give the same p."""
import itertools, numpy as np, pandas as pd
s = pd.read_csv('results/res_small.csv'); b = pd.read_csv('results/res_big.csv'); d = pd.concat([s, b])
d['ratio'] = d.F0 / d.F0_null
sp = {'C. elegans hermaphrodite': 'C. elegans', 'C. elegans male': 'C. elegans', 'Platynereis larva (whole body)': 'Platynereis',
      'Ciona tadpole larva': 'Ciona', 'Drosophila larva brain': 'Drosophila', 'Drosophila adult brain (FlyWire)': 'Drosophila',
      'Mouse V1 mm3 (MICrONS, proofread)': 'Mouse', 'Rat whole brain (BAMS, areal)': 'Rat', 'Macaque cortex 29 areas (Markov FLNe)': 'Macaque'}
d['species'] = d.system.map(sp); d['mammal'] = d.species.isin(['Mouse', 'Rat', 'Macaque']); d['cellular'] = ~d.system.str.contains('areal|FLNe')
def U(x, m): return sum(a > c for a in x[m] for c in x[~m])
def exact(x, m):
    x = np.asarray(x); m = np.asarray(m); obs = U(x, m); k = m.sum(); n = len(x); cnt = tot = 0
    for idx in itertools.combinations(range(n), k):
        mm = np.zeros(n, bool); mm[list(idx)] = True; tot += 1; cnt += U(x, mm) >= obs
    return obs, k * (n - k), tot, cnt / tot
rows = []
for unit, sub in [('datasets, all', d), ('datasets, cellular only', d[d.cellular])]:
    o, mx, tot, p = exact(sub.ratio.values, sub.mammal.values); rows.append(dict(unit=unit, n=len(sub), k=int(sub.mammal.sum()), U=o, U_max=mx, labellings=tot, p=p))
for agg in ('mean', 'min', 'max'):
    for unit, sub in [('species, all', d), ('species, cellular only', d[d.cellular])]:
        g = sub.groupby('species').agg(ratio=('ratio', agg), mammal=('mammal', 'first'))
        o, mx, tot, p = exact(g.ratio.values, g.mammal.values); rows.append(dict(unit=f'{unit} ({agg})', n=len(g), k=int(g.mammal.sum()), U=o, U_max=mx, labellings=tot, p=p))
r = pd.DataFrame(rows); print(r.to_string()); r.to_csv('results/permutation_tests.csv', index=False)
print(d[['system', 'species', 'ratio']].round(3).to_string())
