import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
OUT='figures/'
# Figure 2: LLM perturbation
d=pd.concat([pd.read_csv('results/res_llm_reentry.csv'),pd.read_csv('results/res_llm_reentry_large.csv')])
d['key']=d.model.str.replace('pythia-','Pythia-')+np.where(d.revision=='step0',' (untrained)','')
C={'Pythia-160m':'#257de0','Pythia-410m':'#f47230','Pythia-1b':'#00b894','Pythia-160m (untrained)':'#9dc8f7','Pythia-410m (untrained)':'#f9b48f'}
fig,ax=plt.subplots(1,2,figsize=(9,4.2),gridspec_kw={'width_ratios':[1,2.2]})
# panel A: forced vs free (no flip) vs free (flip)
grp=[('Teacher forcing',d.down_forced),('Free, no token changed',d.down_free[d.token_change_frac==0]),('Free, token changed',d.down_free[d.token_change_frac>0])]
for i,(lab,v) in enumerate(grp):
    rng=np.random.default_rng(i); x=i+rng.uniform(-0.15,0.15,len(v))
    ax[0].scatter(x,v,s=10,color='#666666',alpha=0.5,lw=0)
    ax[0].plot([i-0.25,i+0.25],[v.mean()]*2,color='#191919',lw=2)
    ax[0].text(i,-0.32,f'n={len(v)}',ha='center',fontsize=7.5,color='#666666')
ax[0].set_xticks(range(3)); ax[0].set_xticklabels(['Teacher\nforcing','Free,\nno token\nchanged','Free,\ntoken\nchanged'],fontsize=8)
ax[0].set_ylabel('Downward change (relative to residual norm)',fontsize=8.5); ax[0].set_ylim(-0.4,2.9)
ax[0].set_title('A  Change at or below the perturbed layer',fontsize=9.5,loc='left')
for k,c in C.items():
    s=d[d.key==k]; ax[1].scatter(s.token_change_frac+np.random.default_rng(1).uniform(-0.01,0.01,len(s)),s.down_free,s=16,color=c,edgecolor='white',lw=0.5,label=k)
ax[1].set_xlabel('Share of output tokens changed by the perturbation',fontsize=8.5); ax[1].set_ylim(-0.4,2.9)
ax[1].set_title('B  Free generation: downward change needs a token change',fontsize=9.5,loc='left')
ax[1].legend(frameon=False,fontsize=7.5,loc='upper left')
for a in ax:
    for s_ in ['top','right']: a.spines[s_].set_visible(False)
    a.tick_params(labelsize=8,colors='#666666'); a.grid(axis='y',color='#eeeeee')
fig.text(0.5,0.01,'Pythia models, 348 perturbations; lines in A are means. Untrained = step-0 checkpoint.',ha='center',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig(OUT+'fig3_llm_perturbation.png',dpi=200)
# Figure 3: connectome downward fraction vs null
w=pd.read_csv('results/res_downward_v2.csv')
lab={'C. elegans hermaphrodite':'C. elegans (herm)','C. elegans male':'C. elegans (male)','Platynereis larva (whole body)':'Platynereis larva','Ciona tadpole larva':'Ciona larva','Drosophila larva brain':'Drosophila larva','Drosophila adult brain (FlyWire)':'Drosophila adult (FlyWire)','Mouse V1 mm3 (MICrONS, proofread)':'Mouse V1 (MICrONS)','Rat whole brain (BAMS, areal)':'Rat brain (areal)','Macaque cortex 29 areas (Markov FLNe)':'Macaque cortex (areal)'}
w['grp']=np.where(w.clade.str.contains('Mammalia'),'Mammal','Invertebrate / tunicate')
CC={'Invertebrate / tunicate':'#257de0','Mammal':'#f47230'}
y=np.arange(len(w))[::-1]
fig,ax=plt.subplots(figsize=(7,4.2))
for i,r in w.iterrows():
    c=CC[r.grp]; ax.plot([r.down_null,r.down_frac],[y[i]]*2,color='#bbbbbb',lw=1,zorder=1)
    ax.errorbar(r.down_null,y[i],xerr=r.down_null_sd,fmt='o',ms=7,mfc='white',mec=c,mew=1.5,ecolor=c,elinewidth=1,zorder=2)
    ax.scatter(r.down_frac,y[i],s=50,color=c,edgecolor='white',zorder=3)
    ax.text(1.02,y[i],f'{r.down_frac/r.down_null:.2f}',va='center',fontsize=8,color='#191919',transform=ax.get_yaxis_transform())
ax.text(1.02,len(w)-0.3,'obs/null',fontsize=7.5,color='#666666',transform=ax.get_yaxis_transform())
ax.set_yticks(y); ax.set_yticklabels([lab[s] for s in w.system],fontsize=8.5); ax.set_xlim(0,1)
ax.set_xlabel('Share of response energy reaching nodes below the perturbed node',fontsize=8.5)
for s_ in ['top','right']: ax.spines[s_].set_visible(False)
ax.tick_params(labelsize=8,colors='#666666'); ax.grid(axis='x',color='#eeeeee')
h=[Line2D([],[],marker='o',ls='',color=v,label=k) for k,v in CC.items()]+[Line2D([],[],marker='o',ls='',mfc='white',mec='#666666',label='Null mean ± SD')]
ax.legend(handles=h,frameon=False,fontsize=7.5,loc='lower left')
ax.set_title('Downward spread of a perturbation in linear connectome models',fontsize=10)
fig.tight_layout(rect=(0,0,0.92,1)); fig.savefig(OUT+'fig2_connectome_downward.png',dpi=200)
