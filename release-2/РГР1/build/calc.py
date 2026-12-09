from data import X
import math
n=len(X)
H=35; START=14395   # в сотых
xs=[round(x*100) for x in X]
k=8
edges=[START+H*i for i in range(k+1)]
cnt=[sum(1 for v in xs if edges[i]<=v<edges[i+1]) for i in range(k)]
assert sum(cnt)==n
h=H/100
mid=[(edges[i]+edges[i+1])/200 for i in range(k)]
imax=cnt.index(max(cnt)); C=mid[imax]
u=[i-imax for i in range(k)]
nu=[c*x for c,x in zip(cnt,u)]; nu2=[c*x*x for c,x in zip(cnt,u)]; ctl=[c*(x+1)**2 for c,x in zip(cnt,u)]
S1,S2,SC=sum(nu),sum(nu2),sum(ctl)
assert SC==S2+2*S1+n
M1=S1/n; M2=S2/n
xbar=M1*h+C; D=(M2-M1**2)*h**2; s2=D*n/(n-1)
sigma=math.sqrt(D); s=math.sqrt(s2)
rel=[c/n for c in cnt]; dens=[r/h for r in rel]
cum=[sum(cnt[:i+1]) for i in range(k)]
if __name__=="__main__":
    print(edges,cnt,mid,C,u,nu,nu2,ctl,S1,S2,SC)
    print(M1,M2,xbar,D,s2,sigma,s)
    import numpy as np; print(np.mean(X),np.var(X))
