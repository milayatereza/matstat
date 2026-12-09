import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import rcParams
from calc import *
rcParams['font.family']='DejaVu Serif'; rcParams['mathtext.fontset']='dejavuserif'
def save(fig,name): fig.savefig(name,dpi=200,bbox_inches='tight'); plt.close(fig)

# ECDF (steps at midpoints = variants)
fig,ax=plt.subplots(figsize=(7.2,3.8))
xsl=[mid[0]-h]+mid+[mid[-1]+h]
Fv=[0]+[c/n for c in cum]
ax.hlines(0,xsl[0],mid[0],color='k',lw=2)
for i in range(k):
    ax.hlines(Fv[i+1],mid[i],mid[i+1] if i<k-1 else xsl[-1],color='k',lw=2)
    ax.plot([mid[i]]*2,[Fv[i],Fv[i+1]],'k--',lw=.8)
    ax.plot(mid[i],Fv[i],'o',mfc='w',mec='k',ms=5); 
ax.set_xticks(mid); ax.set_xticklabels([f"{m:.3f}" for m in mid],fontsize=7,rotation=30)
ax.set_yticks([0]+[c/n for c in cum]); ax.set_yticklabels(["0"]+[f"{c/n:.3f}" for c in cum],fontsize=7)
ax.set_xlabel("x"); ax.set_ylabel("F*(x)"); ax.grid(alpha=.3); ax.set_title("Эмпирическая функция распределения F*(x)")
save(fig,"ecdf.png")

# histogram + polygon
fig,ax=plt.subplots(figsize=(7.2,3.8))
lefts=[e/100 for e in edges[:-1]]
ax.bar(lefts,dens,width=h,align='edge',fc='#cfd8ea',ec='k')
ax.set_xticks([e/100 for e in edges]); ax.set_xticklabels([f"{e/100:.2f}" for e in edges],fontsize=7,rotation=30)
ax.set_xlabel("x"); ax.set_ylabel("W$_i$/h"); ax.grid(alpha=.3)
ax.set_title("Гистограмма относительных частот"); save(fig,"hist.png")

fig,ax=plt.subplots(figsize=(7.2,3.8))
ax.plot([mid[0]-h]+mid+[mid[-1]+h],[0]+rel+[0],'k-o',ms=4)
for m,r in zip(mid,rel): ax.annotate(f"{r:.3f}",(m,r),textcoords="offset points",xytext=(0,6),ha='center',fontsize=7)
ax.set_xticks(mid); ax.set_xticklabels([f"{m:.3f}" for m in mid],fontsize=7,rotation=30)
ax.set_xlabel("x$_i$ (середины интервалов)"); ax.set_ylabel("W$_i$"); ax.grid(alpha=.3)
ax.set_title("Полигон относительных частот"); save(fig,"poly.png")

# combined
fig,ax=plt.subplots(figsize=(7.2,3.8))
ax.bar(lefts,rel,width=h,align='edge',fc='#e3e9f5',ec='k')
ax.plot([mid[0]-h]+mid+[mid[-1]+h],[0]+rel+[0],'r-o',ms=4)
ax.set_xticks([e/100 for e in edges]); ax.set_xticklabels([f"{e/100:.2f}" for e in edges],fontsize=7,rotation=30)
ax.set_ylabel("W$_i$"); ax.set_xlabel("x"); ax.grid(alpha=.3); ax.set_title("Гистограмма и полигон на одном рисунке (высоты W$_i$)")
save(fig,"both.png")
