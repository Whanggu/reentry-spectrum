import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
s = pd.read_csv('results/res_small.csv'); b = pd.read_csv('results/res_big.csv')
bio = pd.concat([s, b]); a = pd.read_csv('results/rev_nulls_coarse_all.csv'); tg = pd.read_csv('results/rev_transformer_graphs.csv')
order = ['C. elegans hermaphrodite', 'C. elegans male', 'Platynereis larva (whole body)', 'Ciona tadpole larva', 'Drosophila larva brain',
         'Drosophila adult brain (FlyWire)', 'Mouse V1 mm3 (MICrONS, proofread)', 'Rat whole brain (BAMS, areal)', 'Macaque cortex 29 areas (Markov FLNe)']
short = ['C. elegans (herm)', 'C. elegans (male)', 'Platynereis larva', 'Ciona larva', 'Drosophila larva', 'Drosophila adult (FlyWire)',
         'Mouse V1 (MICrONS)', 'Rat brain (areal)', 'Macaque cortex (areal)']
revname = ['C. elegans hermaphrodite', 'C. elegans male', 'Platynereis larva', 'Ciona larva', 'Drosophila larva', 'Drosophila adult (FlyWire)',
           'Mouse V1 (MICrONS)', 'Rat brain (areal)', 'Macaque cortex (areal)']
bio = bio.set_index('system').loc[order].reset_index()
mamm = [False] * 6 + [True] * 3; areal = [False] * 7 + [True] * 2
C = {'inv': '#257de0', 'mam': '#f47230', 'tf': '#00b894', 'ctl': '#7d5fd3'}
fig, ax = plt.subplots(1, 2, figsize=(10, 5.6), gridspec_kw=dict(width_ratios=[1, 1.15]))
# panel a: reciprocity
rows = [(sh, r.reciprocity, r.reciprocity_null, C['mam' if mm else 'inv'], ar) for sh, (_, r), mm, ar in zip(short, bio.iterrows(), mamm, areal)]
tgp = tg.set_index(['system', 'note'])
extra = [('Transformer, one pass', tg.iloc[0].reciprocity, C['tf']), ('Transformer + AR loop', tg.iloc[1].reciprocity, C['tf']),
         ('Looped transformer (control)', tg.iloc[8].reciprocity, C['ctl']), ('Hierarchical RNN (control)', tg.iloc[10].reciprocity, C['ctl'])]
labels = [r[0] for r in rows] + [e[0] for e in extra]; y = np.arange(len(labels))[::-1]
for i, (sh, v, nv, c, ar) in enumerate(rows):
    ax[0].plot([nv, v], [y[i]] * 2, color='#bbbbbb', lw=1, zorder=1)
    ax[0].scatter(nv, y[i], s=38, facecolor='white', edgecolor=c, lw=1.5, zorder=2)
    ax[0].scatter(v, y[i], s=48, color=c, marker='s' if ar else 'o', edgecolor='white', lw=1, zorder=3)
for j, (sh, v, c) in enumerate(extra):
    ax[0].scatter(v, y[len(rows) + j], s=48, color=c, marker='D', edgecolor='white', lw=1, zorder=3)
ax[0].set_yticks(y); ax[0].set_yticklabels(labels, fontsize=8.5); ax[0].set_xlim(-0.02, 0.85)
ax[0].set_title('a  Reciprocity (share of links returned)', fontsize=10, loc='left', color='#191919')
# panel b: F0 ratio under three nulls
nulls = [('degree', 'o', 'Degree-preserving'), ('strength', '^', 'Degree + strength-preserving'), ('binary', 'v', 'Unweighted (binary)')]
o = a[a.level == 'original'].pivot_table(index='system', columns='null', values='F0_ratio')
o.loc['Drosophila adult (FlyWire)', 'degree'] = bio.iloc[5].F0 / bio.iloc[5].F0_null
o.loc['Mouse V1 (MICrONS)', 'degree'] = bio.iloc[6].F0 / bio.iloc[6].F0_null
yb = np.arange(9)[::-1]
for i, (rn, mm, ar) in enumerate(zip(revname, mamm, areal)):
    c = C['mam' if mm else 'inv']
    for k, (nk, mk, _) in enumerate(nulls):
        v = o.loc[rn, nk]; ax[1].scatter(v, yb[i] + (k - 1) * 0.22, s=34, marker=mk, color=c, edgecolor='white', lw=0.6, zorder=3)
ax[1].axvline(1, color='#666666', lw=1, ls='--', zorder=1)
ax[1].set_yticks(yb); ax[1].set_yticklabels(short, fontsize=8.5)
ax[1].set_xlim(0.75, 1.7); ax[1].set_title('b  Trophic incoherence, observed / null mean', fontsize=10, loc='left', color='#191919')
ax[1].set_xlabel('← more trophically coherent than null   |   less trophically coherent than null →', fontsize=7, color='#666666')
for a_ in ax:
    a_.grid(axis='x', color='#eeeeee')
    for sp_ in ['top', 'right']: a_.spines[sp_].set_visible(False)
    a_.tick_params(colors='#666666', labelsize=8)
h = [Line2D([], [], marker='o', ls='', color=C['inv'], label='Invertebrate / tunicate'), Line2D([], [], marker='o', ls='', color=C['mam'], label='Mammal'),
     Line2D([], [], marker='D', ls='', color=C['tf'], label='Transformer'), Line2D([], [], marker='D', ls='', color=C['ctl'], label='Recurrent control'),
     Line2D([], [], marker='o', ls='', markerfacecolor='white', markeredgecolor='#666666', label='Degree-preserving null mean (panel a)'),
     Line2D([], [], marker='s', ls='', color='#999999', label='Areal network')] + \
    [Line2D([], [], marker=mk, ls='', color='#999999', label=lb + ' null') for _, mk, lb in nulls]
fig.legend(handles=h, loc='lower center', ncol=5, frameon=False, fontsize=7.5)
fig.suptitle('Reciprocity and trophic incoherence relative to three null models', fontsize=11, color='#191919')
fig.text(0.5, 0.115, 'Cellular networks unless marked areal. Transformer and control graphs are component- or layer-level and unweighted.', ha='center', fontsize=7, color='#666666')
fig.tight_layout(rect=(0, 0.14, 1, 0.95)); fig.savefig('figures/fig1_reentry_spectrum_v3.png', dpi=200)
print(o.round(3))
