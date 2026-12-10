import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
s=pd.read_csv('results/res_small.csv'); b=pd.read_csv('results/res_big.csv'); t=pd.read_csv('results/res_transformer.csv')
bio=pd.concat([s,b]); 
order=['C. elegans hermaphrodite','C. elegans male','Platynereis larva (whole body)','Ciona tadpole larva','Drosophila larva brain','Drosophila adult brain (FlyWire)','Mouse V1 mm3 (MICrONS, proofread)','Rat whole brain (BAMS, areal)','Macaque cortex 29 areas (Markov FLNe)']
bio=bio.set_index('system').loc[order].reset_index()
bio['group']=np.where(bio.clade.str.contains('Mammalia'),'Mammal','Invertebrate / tunicate')
t=t[t.system.str.contains('GPT-2 small|70B')].copy(); t['group']='Transformer LLM'
allr=pd.concat([bio,t],ignore_index=True)
cols=['system','clade','resolution','n','m','reciprocity','reciprocity_null','reciprocity_z','scc_frac','rho_norm','rho_norm_z','F0','F0_null','F0_z','back_frac','back_frac_null','back_frac_z','n_null']
allr[[c for c in cols if c in allr]].round(4).to_csv('results/reentry_metrics_table.csv',index=False)
C={'Invertebrate / tunicate':'#257de0','Mammal':'#f47230','Transformer LLM':'#00b894'}
lab={'C. elegans hermaphrodite':'C. elegans (herm)','C. elegans male':'C. elegans (male)','Platynereis larva (whole body)':'Platynereis larva','Ciona tadpole larva':'Ciona larva','Drosophila larva brain':'Drosophila larva','Drosophila adult brain (FlyWire)':'Drosophila adult (FlyWire)','Mouse V1 mm3 (MICrONS, proofread)':'Mouse V1 (MICrONS)','Rat whole brain (BAMS, areal)':'Rat brain (areal)','Macaque cortex 29 areas (Markov FLNe)':'Macaque cortex (areal)',
 'GPT-2 small (single pass)':'GPT-2 small, one pass','GPT-2 small (with autoregressive loop)':'GPT-2 small + AR loop','Llama-2-70B-like (single pass)':'70B-like, one pass','Llama-2-70B-like (with autoregressive loop)':'70B-like + AR loop'}
y=np.arange(len(allr))[::-1]
fig,ax=plt.subplots(1,2,figsize=(9,5.2),sharey=True)
for a,(k,title) in zip(ax,[('reciprocity','Reciprocity (share of links returned)'),('back_frac','Lateral/backward share of synaptic weight')]):
    for i,r in allr.iterrows():
        c=C[r.group]
        if not np.isnan(r.get(k+'_null',np.nan)):
            a.plot([r[k+'_null'],r[k]],[y[i]]*2,color='#bbbbbb',lw=1,zorder=1)
            a.scatter(r[k+'_null'],y[i],s=40,facecolor='white',edgecolor=c,lw=1.5,zorder=2)
        a.scatter(r[k],y[i],s=48,color=c,edgecolor='white',lw=1,zorder=3)
    a.set_title(title,fontsize=10,color='#191919'); a.grid(axis='x',color='#eeeeee'); a.set_xlim(-0.02,0.85)
    for sp_ in ['top','right']: a.spines[sp_].set_visible(False)
    a.tick_params(colors='#666666',labelsize=8)
ax[0].set_yticks(y); ax[0].set_yticklabels([lab[s_] for s_ in allr.system],fontsize=8.5)
from matplotlib.lines import Line2D
h=[Line2D([],[],marker='o',ls='',color=v,label=k) for k,v in C.items()]+[Line2D([],[],marker='o',ls='',markerfacecolor='white',markeredgecolor='#666666',label='Degree-preserving null (mean)')]
fig.legend(handles=h,loc='lower center',ncol=4,frameon=False,fontsize=8)
fig.suptitle('Reentry metrics across connectomes and transformer wiring graphs',fontsize=11,color='#191919')
fig.text(0.5,0.075,'Filled = observed, hollow = null. Cellular and areal resolutions mixed; MICrONS is a partial 1 mm³ volume; transformer graphs are component-level, unweighted.',ha='center',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.1,1,0.95)); fig.savefig('figures/fig1_reentry_spectrum.png',dpi=200)
print(allr[['system','reciprocity','reciprocity_null','F0','F0_null','F0_z','back_frac','back_frac_null']].round(3).to_string())
