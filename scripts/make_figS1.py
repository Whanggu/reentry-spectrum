"""Figure S1: convergence of constrained nulls (null F0 / observed F0 against attempted swaps per edge)."""
import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = 'results/'
cell = pd.concat([pd.read_csv(R + f'null_diag_trace_{p}.csv') for p in ('small', 'flywire', 'microns')])
cell = cell[~cell.system.str.contains('areal')]
dense = pd.read_csv(R + 'dense_conv_trace.csv')
def prep(t):
    t = t.copy(); t['k'] = t.swaps_per_edge.round(2); obs = t[t.k == 0].groupby('system').F0.first()
    m = t[t.k > 0].groupby(['system', 'null', 'k']).F0.mean().reset_index(); m['r'] = m.F0 / m.system.map(obs); return m
pal = ['#257de0', '#00b894', '#7d5fd3', '#e0a100', '#d6336c', '#0b8fa8', '#f47230']
fig, ax = plt.subplots(1, 2, figsize=(10.5, 4.2))
for a, t, title in ((ax[0], prep(cell), 'a  Cellular networks'), (ax[1], prep(dense), 'b  Dense areal-scale graphs')):
    for i, s in enumerate(t.system.unique()):
        for nl, ls in (('degree', '-'), ('strength', '--')):
            u = t[(t.system == s) & (t.null == nl)]
            a.plot(u.k, u.r, ls, marker='o', ms=3, lw=1.3, color=pal[i % len(pal)], label=s if nl == 'degree' else None)
    a.set_xscale('log'); a.axhline(1, color='#999999', lw=0.8, ls=':')
    a.set_xlabel('Attempted swaps per edge', fontsize=8, color='#666666'); a.set_ylabel('Null F0 / observed F0', fontsize=8, color='#666666')
    a.set_title(title, fontsize=10, loc='left', color='#191919'); a.legend(frameon=False, fontsize=6.5, loc='upper center', bbox_to_anchor=(0.5, -0.17), ncol=2)
    a.grid(color='#eeeeee'); a.tick_params(colors='#666666', labelsize=8)
    for sp_ in ('top', 'right'): a.spines[sp_].set_visible(False)
fig.text(0.5, -0.09, 'Solid: degree-preserving null; dashed: degree- and strength-preserving null. Means of 3 replicates (1 for FlyWire and MICrONS neurons; 5 in b). '
         'The analyses in Table 3 used 10 swaps per edge (3 for FlyWire and MICrONS neurons).', ha='center', fontsize=7, color='#666666')
fig.tight_layout(); fig.savefig('figures/figS1_null_convergence.png', dpi=200, bbox_inches='tight')
