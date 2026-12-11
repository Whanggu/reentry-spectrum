import os; os.makedirs('supplementary', exist_ok=True)
import pandas as pd, numpy as np
R = 'results/'; out = []
def md(df): 
    cols = list(df.columns); s = '| ' + ' | '.join(cols) + ' |\n| ' + ' | '.join(['---'] * len(cols)) + ' |\n'
    for _, r in df.iterrows(): s += '| ' + ' | '.join(str(v) for v in r.values) + ' |\n'
    return s
out.append('# Supplementary material\n\n**A reentry spectrum across nervous systems and language models: benchmarking theory-derived indicators of consciousness**\n\nJong Seok Bae\n')
# S1
S = pd.concat([pd.read_csv(R + f'null_diag_summary_{p}.csv') for p in ('small', 'coarse', 'flywire', 'microns')])
g = S.groupby(['system', 'null'], sort=False).agg(n=('n', 'first'), m=('m', 'first'), acc=('acceptance', 'mean'), ov=('overlap_final', 'mean'),
     med=('instr_med_err', 'mean'), mx=('instr_max_err', 'max'), nw=('n_weight_values', 'first'), att=('attempted', 'first')).reset_index()
g['swaps'] = (g.att / g.m).round(0).astype(int)
g['density'] = g.m / (g.n * (g.n - 1))
def serr(r):
    if r['null'] == 'degree': return 'out-strength exact; in-strength median %.0f%%' % (100 * r.med)
    if r.mx < 1e-9: return 'exact'
    return 'median %.1f%%, max %.0f%%' % (100 * r.med, 100 * r.mx)
t1 = pd.DataFrame({'Network': g.system.str.replace(' [class]', ' (cell classes)', regex=False), 'Null': g['null'], 'Nodes': g.n, 'Edges': g.m,
                   'Density': g.density.map(lambda x: f'{x:.3f}'), 'Swaps per edge': g.swaps, 'Accepted': (100 * g.acc).round(1).astype(str) + '%',
                   'Original edges kept': (100 * g.ov).round(1).astype(str) + '%', 'Distinct weights': g.nw, 'In-strength error': g.apply(serr, axis=1)})
out.append('## Table S1. Diagnostics of the degree-preserving and degree- and strength-preserving nulls\n\nOne to three replicate nulls per row (one for FlyWire and MICrONS neurons). Accepted: share of attempted swaps that were carried out. Original edges kept: share of the observed directed edges still present at the end. In-strength error: relative difference between each node\'s in-strength in the null and in the observed graph (out-strength is kept exactly by both nulls). Strength-preserving swaps used classes of identical weight when a network had at most 200 distinct weight values and 50 quantile classes otherwise, with the original weights unchanged; strengths are then kept only approximately.\n\n' + md(t1))
D = pd.read_csv(R + 'dense_conv_trace.csv'); D['k'] = D.swaps_per_edge.round(0); obs = D[D.k == 0].groupby('system').F0.first()
mm = D[D.k > 0].groupby(['system', 'null', 'k']).F0.mean().unstack(); rr = (1 / mm.div(obs, axis=0, level=0)).round(2)
rr.columns = [f'{int(c)} swaps/edge' for c in rr.columns]; rr = rr.reset_index().rename(columns={'system': 'Network', 'null': 'Null'})
out.append('## Table S1b. Long-run F0 ratios (observed / null mean) for the dense areal-scale graphs\n\nFive replicate nulls per entry. Under the degree-preserving null the ratio keeps rising with the number of swaps for the fly home-neuropil and MICrONS bin graphs; the values in Table 3 of the main text (10 swaps per edge) are therefore conservative. Under the strength-preserving null these graphs move little from the observed graph (Table S1), so ratios near 1 do not show that they are as layered as chance.\n\n' + md(rr))
# S2 full null results
A = pd.read_csv('results/rev_nulls_coarse_all.csv')
def ms(r, k):
    sd = abs(r[k + '_delta'] / r[k + '_z']) if r[k + '_z'] == r[k + '_z'] and r[k + '_z'] != 0 else 0.0
    return f"{r[k]:.3f} / {r[k + '_null']:.3f} ± {sd:.3f}"
t2 = pd.DataFrame({'Network': A.system, 'Resolution': A.level, 'Null': A['null'], 'n nulls': A.n_null,
                   'Reciprocity obs / null ± SD': [ms(r, 'reciprocity') for _, r in A.iterrows()],
                   'F0 obs / null ± SD': [ms(r, 'F0') for _, r in A.iterrows()],
                   'Backward share obs / null ± SD': [ms(r, 'back_frac') for _, r in A.iterrows()]})
B = pd.concat([pd.read_csv('results/res_small.csv'), pd.read_csv('results/res_big.csv')])
def sdz(r, k): return abs((r[k] - r[k + '_null']) / r[k + '_z']) if r[k + '_z'] == r[k + '_z'] and r[k + '_z'] != 0 else 0.0
t2b = pd.DataFrame({'Network': B.system, 'n nulls': B.n_null,
                    'Reciprocity': [f"{r.reciprocity:.3f} / {r.reciprocity_null:.3f} ± {sdz(r, 'reciprocity'):.3f}" for _, r in B.iterrows()],
                    'Largest SCC': [f"{r.scc_frac:.3f} / {r.scc_frac_null:.3f} ± {sdz(r, 'scc_frac'):.3f}" for _, r in B.iterrows()],
                    'F0': [f"{r.F0:.3f} / {r.F0_null:.3f} ± {sdz(r, 'F0'):.3f}" for _, r in B.iterrows()],
                    'Backward share': [f"{r.back_frac:.3f} / {r.back_frac_null:.3f} ± {sdz(r, 'back_frac'):.3f}" for _, r in B.iterrows()]})
out.append('## Table S2. Observed values and null means ± SD\n\n**(a) Primary degree-preserving null (Table 1 of the main text), including the largest strongly connected component (SCC, fraction of nodes).**\n\n' + md(t2b) +
           '\n**(b) Alternative nulls and coarse-grained graphs (Table 3 of the main text).** Weight permutation keeps the observed topology, so reciprocity is unchanged by construction (null SD 0 up to floating-point rounding). Binary rows compare the unweighted graph with degree-preserving nulls of the unweighted graph.\n\n' + md(t2))
# S3 downward
W = pd.read_csv('results/res_downward_v2.csv')
t3 = pd.DataFrame({'Network': W.system, 'Observed (mean ± SD over sources)': [f'{a:.3f} ± {b:.3f}' for a, b in zip(W.down_frac, W.down_sd)],
                   'Null mean ± SD (across nulls)': [f'{a:.3f} ± {b:.3f}' for a, b in zip(W.down_null, W.down_null_sd)],
                   'Ratio': (W.down_frac / W.down_null).round(2), 'Nulls': [3 if ('FlyWire' in s or 'MICrONS' in s) else 10 for s in W.system]})
out.append('## Table S3. Downward share of perturbation response energy (Figure 2)\n\n100 source nodes from the top quartile of trophic levels (8 for the 29-area macaque graph). Each null had its trophic levels recomputed and its own sources drawn from its own top quartile, so the comparison asks whether a network of the same degrees would send less of a high-level perturbation down its own hierarchy. With 3 nulls for FlyWire and MICrONS the null SD is only indicative; Figure 2 is descriptive.\n\n' + md(t3))
# S4 permutation
P = pd.read_csv(R + 'permutation_tests.csv'); P['p'] = P.p.round(3)
out.append('## Table S4. Exact one-sided permutation tests on the F0 ratio (degree-preserving null)\n\nStatistic: Mann–Whitney U, the number of mammalian–non-mammalian pairs in which the mammalian ratio is larger. p is the share of all relabellings with the same group sizes whose U is at least the observed value. Species with two datasets were merged by the mean, minimum or maximum of their ratios. With complete separation p equals 1 / (number of labellings), the smallest value attainable. The all-network tests confound clade with resolution, since two of the three mammalian networks are areal.\n\n' + md(P.rename(columns={'unit': 'Unit', 'n': 'n', 'k': 'mammalian', 'U_max': 'U max', 'labellings': 'Labellings'})))
# S5 transformer graphs
T = pd.read_csv('results/rev_transformer_graphs.csv'); T0 = pd.read_csv('results/res_transformer.csv')
t5 = pd.concat([pd.DataFrame({'Graph': T0.system, 'Construction': 'AR unit weight', 'Nodes': T0.n, 'Edges': T0.m, 'Reciprocity': T0.reciprocity.map(lambda x: f'{x:.4f}'),
                               'Largest SCC': T0.scc_frac.map(lambda x: f'{x:.3f}'), 'F0': T0.F0.round(3), 'Backward share': T0.back_frac.map(lambda x: f'{x:.4f}')}),
                pd.DataFrame({'Graph': T.system, 'Construction': T.note.fillna('–'), 'Nodes': T.n, 'Edges': T.m, 'Reciprocity': T.reciprocity.map(lambda x: f'{x:.4f}'),
                              'Largest SCC': T.scc_frac.map(lambda x: f'{x:.3f}'), 'F0': T.F0.round(3), 'Backward share': T.back_frac.map(lambda x: f'{x:.4f}')})])
out.append('## Table S5. Transformer and recurrent-control graphs\n\nLargest SCC: fraction of nodes in the largest strongly connected component. A single autoregressive (AR) edge from unembedding to embedding puts every component on one directed cycle (SCC = 1) although reciprocity stays near zero, so reciprocity alone does not detect this loop. Reciprocity and SCC do not depend on the AR edge weight by definition; F0 and backward share do.\n\n' + md(t5))
# S6 positive control
F = pd.read_csv('results/rev_llm_feedback.csv'); F['noflip'] = F.argmax_change_frac == 0
g6 = F.groupby(['mode', 'lam']).agg(n=('down_forced', 'size'), nz=('down_forced', lambda x: int((x > 0).sum())), mean=('down_forced', 'mean'), sd=('down_forced', 'std'),
     mn=('down_forced', 'min'), mx=('down_forced', 'max'), up=('up_forced', 'mean'), nf=('noflip', 'sum')).reset_index()
nfm = F[F.noflip].groupby(['mode', 'lam']).down_forced.mean().values
t6 = pd.DataFrame({'Feedback': g6['mode'].map({'soft': 'Soft token', 'hidden': 'Hidden state'}).where(g6.lam > 0, 'None (standard)'), 'λ': g6.lam, 'Trials': g6.n, 'Non-zero': g6.nz,
                   'Mean ± SD': [f'{a:.4f} ± {b:.4f}' for a, b in zip(g6['mean'], g6.sd)], 'Min–max': [f'{a:.4f}–{b:.4f}' for a, b in zip(g6.mn, g6.mx)],
                   'Trials with no predicted-token change': g6.nf.astype(int), 'Mean in those trials': [f'{x:.4f}' for x in nfm], 'Upward change, mean': g6.up.round(4)})
out.append('## Table S6. Continuous-feedback positive control (Pythia-160M, teacher forcing; Figure 4)\n\nDownward change: mean relative change ‖Δh‖/‖h‖ of the residual stream entering blocks 0 to l at positions after the perturbation. Computation in 32-bit floating point; a value counts as zero only if it is exactly zero. The smallest non-zero value (7.7 × 10⁻⁴) is more than 6,000 times float32 machine epsilon (1.2 × 10⁻⁷). Per-trial values are in results/rev_llm_feedback.csv.\n\n' + md(t6))
out.append('## Figure S1. Convergence of the constrained nulls\n\n![Figure S1](../figures/figS1_null_convergence.png)\n\nNull F0 divided by observed F0 against the number of attempted swaps per edge (log scale). (a) Cellular networks: null F0 reaches a plateau within one to two swaps per edge under both nulls, well below the 10 (3 for FlyWire and MICrONS) used in the main analyses. (b) Dense areal-scale graphs: under the degree-preserving null, null F0 keeps falling for the fly home-neuropil and MICrONS bin graphs up to 200 swaps per edge, so their observed/null ratios in Table 3 are conservative; the strength-preserving null barely moves these graphs from the observed one.\n')
open('supplementary/supplementary_material.md', 'w').write('\n'.join(out))
