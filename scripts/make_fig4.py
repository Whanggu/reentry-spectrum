"""Figure 4: continuous-feedback positive control (Pythia-160M, teacher forcing)."""
import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
d = pd.read_csv('results/rev_llm_feedback.csv'); d['noflip'] = d.argmax_change_frac == 0
C = {'std': '#666666', 'soft': '#257de0', 'hidden': '#f47230'}
INK = '#191919'; MUTED = '#666666'
fig = plt.figure(figsize=(11, 4.2))
gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 1.2, 1.0], wspace=0.38)
# (a) schematic
ax = fig.add_subplot(gs[0]); ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis('off')
ax.set_title('a  Feedback routes from output to input', fontsize=10, loc='left', color=INK)
def box(x, y, w, h, t, fc='#f4f4f4'):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.05,rounding_size=0.15', fc=fc, ec='#bbbbbb', lw=0.8))
    ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=7.5, color=INK)
for col, x in ((0, 0.0), (1, 7.2)):
    lab = 't − 1' if col == 0 else 't'
    box(x, 0.8, 2.8, 1.0, f'input\nembedding ({lab})')
    box(x, 2.4, 2.8, 3.4, f'layers 1…L\n(position\n{lab})', fc='#fafafa')
    box(x, 6.4, 2.8, 1.0, f'output ({lab})')
    ax.annotate('', xy=(x + 1.4, 2.4), xytext=(x + 1.4, 1.8), arrowprops=dict(arrowstyle='->', color='#999999', lw=1))
    ax.annotate('', xy=(x + 1.4, 6.4), xytext=(x + 1.4, 5.8), arrowprops=dict(arrowstyle='->', color='#999999', lw=1))
def route(c, rad, y0, txt, ty, ls='-'):
    a = FancyArrowPatch((2.9, y0), (7.1, 1.3), connectionstyle=f'arc3,rad={rad}', arrowstyle='-|>', mutation_scale=10, color=c, lw=1.6, ls=ls)
    ax.add_patch(a); ax.text(5.0, ty, txt, ha='center', fontsize=6.8, color=c, bbox=dict(fc='white', ec='none', pad=0.5))
route(C['std'], -0.35, 7.1, 'sampled token only\n(standard, λ = 0)', 8.3, ls='--')
route(C['soft'], -0.05, 6.8, 'soft token\nλ · p(t−1) · Emb', 5.2)
route(C['hidden'], 0.3, 6.5, 'hidden state\nλ · h_L(t−1)', 2.6)
ax.text(5.0, 0.05, 'Input tokens are teacher-forced in every condition', ha='center', fontsize=7, color=MUTED)
# (b) trial-level
ax = fig.add_subplot(gs[1]); conds = [('soft', 0.0, 'λ = 0'), ('soft', 0.1, 'soft\n0.1'), ('soft', 0.3, 'soft\n0.3'), ('hidden', 0.1, 'hidden\n0.1'), ('hidden', 0.3, 'hidden\n0.3')]
floor = 2e-4; rng = np.random.default_rng(0)
for i, (m, lam, lab) in enumerate(conds):
    s = d[(d['mode'] == m) & (d.lam == lam)]; c = C['std'] if lam == 0 else C[m]
    v = s.down_forced.values; vv = np.where(v > 0, v, floor); jit = rng.uniform(-0.18, 0.18, len(v))
    ax.scatter(i + jit[~s.noflip.values], vv[~s.noflip.values], s=11, color=c, alpha=0.65, lw=0, zorder=2)
    ax.scatter(i + jit[s.noflip.values], vv[s.noflip.values], s=13, facecolor='white', edgecolor=c, lw=0.9, zorder=3)
    if lam > 0: ax.plot([i - 0.28, i + 0.28], [v.mean()] * 2, color=INK, lw=1.6, zorder=4)
ax.set_yscale('log'); ax.set_ylim(1.2e-4, 0.08); 
ax.set_yticks([floor, 1e-3, 1e-2]); ax.set_yticklabels(['exactly 0', '0.001', '0.01'])
ax.set_xticks(range(len(conds))); ax.set_xticklabels([c[2] for c in conds], fontsize=8)
ax.set_ylabel('Downward change, ‖Δh‖/‖h‖ (layers ≤ l, later positions)', fontsize=7.5, color=MUTED)
ax.set_title('b  Trial-level responses (48 per condition)', fontsize=10, loc='left', color=INK)
ax.text(0.35, 2.9e-4, '0/48 non-zero', ha='left', fontsize=7, color=MUTED)
# (c) lambda dependence
ax = fig.add_subplot(gs[2])
for m in ('soft', 'hidden'):
    lams = [0.0, 0.1, 0.3]; mu = [0.0]; mu_nf = [0.0]
    for lam in (0.1, 0.3):
        s = d[(d['mode'] == m) & (d.lam == lam)]; mu.append(s.down_forced.mean()); mu_nf.append(s[s.noflip].down_forced.mean())
    ax.plot(lams, mu, '-o', color=C[m], ms=5, lw=1.8, label=f'{"Soft-token" if m == "soft" else "Hidden-state"}, all trials')
    ax.plot(lams, mu_nf, '--o', color=C[m], ms=5, lw=1.2, mfc='white', label=f'{"Soft-token" if m == "soft" else "Hidden-state"}, no predicted token changed')
ax.set_xticks([0, 0.1, 0.3]); ax.set_xlabel('Feedback strength λ', fontsize=8, color=MUTED)
ax.set_ylabel('Mean downward change', fontsize=8, color=MUTED)
ax.set_title('c  Mean response by λ', fontsize=10, loc='left', color=INK)
ax.set_ylim(-0.0005, 0.027); ax.legend(frameon=False, fontsize=6.6, loc='upper left')
for a_ in fig.axes[1:]:
    a_.grid(axis='y', color='#eeeeee'); a_.tick_params(colors=MUTED, labelsize=8)
    for sp_ in ('top', 'right'): a_.spines[sp_].set_visible(False)
fig.text(0.5, -0.02, 'Pythia-160M, teacher forcing. In b, hollow points are trials in which the perturbation changed no predicted token anywhere in the continuation; bars are means.',
         ha='center', fontsize=7.2, color=MUTED)
fig.savefig('figures/fig4_positive_control.png', dpi=200, bbox_inches='tight')
