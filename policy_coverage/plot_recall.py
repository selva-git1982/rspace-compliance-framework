import matplotlib.pyplot as plt
from statistics import mean
import csv
with open('recall.csv') as f:
    rows=list(csv.DictReader(f))
fig,ax=plt.subplots(figsize=(3.36,1.85))
fig.subplots_adjust(left=.36,right=.83,bottom=.2,top=.85)
for i,name in enumerate(['authorization','encryption','integrity','lineage','validation_approval','audit_trail','policy_version']):
    vals=[float(r['recall']) for r in rows if r['method']=='without_'+name]
    ax.plot([.78,.93],[i,i],color='#dddddd',lw=.5)
    ax.scatter(vals,[i]*10,s=9,color='#487bac',alpha=.44,linewidths=0,zorder=3)
    ax.scatter(mean(vals),i,s=12,c='black',marker='D',zorder=4)
    ax.text(.94,i,f'{mean(vals):.3f}',va='center',fontsize=7)
    ax.text(.775,i,name.replace('_',' ').capitalize(),ha='right',va='center',fontsize=7)
for x in [.8,.9]:
    ax.axvline(x,color='#888888',linestyle=':',lw=.8)
for x,t in [(.775,'Omitted check'),(.93,'Recall'),(.94,'Mean')]:
    ax.text(x,-.95,t,ha='left' if x==.94 else 'right',weight='bold',fontsize=7)
ax.set(xlim=(.78,.93),ylim=(6.55,-.5),yticks=[],xticks=[.8,.85,.9])
ax.tick_params(axis='x',labelsize=7,length=0)
for s in ax.spines.values():s.set_visible(False)
fig.savefig('recall.png',dpi=450)
