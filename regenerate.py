from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
root=Path(__file__).resolve().parent
out=root/'generated';out.mkdir(exist_ok=True)
s=pd.read_csv(root/'seed_metrics.csv'); c=pd.read_csv(root/'class_metrics.csv'); r=pd.read_csv(root/'runtime.csv'); p=pd.read_csv(root/'published.csv')
cols=list(s.columns[2:]); order=['Previous reproduction','MT-ATFL','FA-DML']
summary=s.groupby('method',sort=False)[cols].agg(['mean','std']); summary.to_csv(out/'table2_summary.csv',float_format='%.4f'); s.to_csv(out/'table1_seeds.csv',index=False)
p.to_csv(out/'table3_published.csv',index=False)
cost = r.groupby('method', sort=False).agg(parameters=('parameters','first'), gflops=('gflops','first'), inference_ms_mean=('inference_ms','mean'), inference_ms_sd=('inference_ms','std'), fps_mean=('fps','mean'), fps_sd=('fps','std')).reset_index()
cost['gpu'] = 'Tesla T4'
pub = p.loc[p.method == 'YOLO11-AU-IR'].iloc[0]
# Published FPS SD: Chen et al. (2025), Table 5. Inference-only latency not reported here.
cost.loc[len(cost)] = ['Published YOLO11-AU-IR', pub.parameters, pub.gflops, np.nan, np.nan, pub.fps, 0.74, 'RTX 3090']
cost.to_csv(out/'table4_cost.csv',index=False,float_format='%.4f')
c.groupby(['method','class'],sort=False)[['box_map5095','mask_map5095']].agg(['mean','std']).to_csv(out/'table5_subgroups.csv',float_format='%.4f')
# Source-provided values are rounded; summary may differ by 0.01 from full precision.
fig,ax=plt.subplots(figsize=(6.6,3.5)); metrics=['box_map50','box_map5095','mask_map5095']; labels=['Box AP50','Box AP50–95','Mask AP50–95']; x=np.arange(3); marks=['o','s','^']; colors=['#777777','#225b84','#b36536']
for j,m in enumerate(order):
 a=s[s.method==m]; mean=a[metrics].mean(); sd=a[metrics].std(); ax.errorbar(x+(j-1)*.20,mean,yerr=sd,fmt=marks[j],capsize=3,color=colors[j],label=m)
ax.set_xticks(x,labels); ax.set_ylabel('Average precision (%)'); ax.set_ylim(48,102); ax.grid(axis='y',alpha=.25); ax.legend(frameon=False,fontsize=8,loc='lower left'); fig.tight_layout();fig.savefig(out/'fig1_accuracy.png',dpi=220);plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(6.6,3.3),sharey=True); groups=['Large','Normal','Tiny']; x=np.arange(3)
for ax,metric,title in zip(axes,['box_map5095','mask_map5095'],['Box AP50–95','Mask AP50–95']):
 for j,m in enumerate(order[1:]):
  a=c[c.method==m].groupby('class')[metric]; mu=a.mean().reindex(groups); sd=a.std().reindex(groups); ax.errorbar(x+(j-.5)*.2,mu,yerr=sd,fmt=marks[j+1],color=colors[j+1],capsize=3,label=m)
 ax.set_title(title,fontsize=10);ax.set_xticks(x,groups);ax.set_ylim(44,84);ax.grid(axis='y',alpha=.25)
axes[0].set_ylabel('Average precision (%)');axes[1].legend(frameon=False,fontsize=8,loc='upper right');fig.tight_layout();fig.savefig(out/'fig2_subgroups.png',dpi=220);plt.close(fig)
print(summary.round(2).to_string());print(c.groupby(['method','class']).mean(numeric_only=True).round(2));print(r.groupby('method').mean(numeric_only=True).round(2))
