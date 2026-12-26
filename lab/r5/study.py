"""R5 screening calculations, SI units. Run offline, no external data."""
import csv, math, json
from pathlib import Path
import numpy as np
from scipy.sparse import diags,eye,kron
from scipy.sparse.linalg import spsolve
from matplotlib import pyplot as plt
out=Path(__file__).parent
# Inviscid flow past a smooth 2D ellipse approximating the side silhouette.
# Harmonic streamfunction on a uniform mesh with constant psi on the body.
def flow(step):
    x=np.arange(-240,241,step); y=np.arange(-110,111,step)
    X,Y=np.meshgrid(x,y)
    solid=(X/54)**2+(Y/12.1)**2<=1
    free=(~solid)&(abs(X)<240)&(abs(Y)<110)
    def lap(n):
        return diags([-1,2,-1],[-1,0,1],shape=(n,n))
    A=(kron(eye(len(y)),lap(len(x)))+kron(lap(len(y)),eye(len(x)))).tocsr()
    psi=np.where(solid,0.,Y).ravel()
    idx=free.ravel()
    psi[idx]=0
    rhs=-(A@psi)[idx]
    psi[idx]=spsolve(A[idx][:,idx],rhs)
    assert abs((A@psi)[idx]).max()<1e-8
    u,v=np.gradient(psi.reshape(Y.shape),step)
    return X,Y,np.ma.masked_where(solid,np.hypot(u,v)),psi.reshape(Y.shape)
X,Y,speed,psi=flow(1)
fig,ax=plt.subplots(figsize=(10,3.3),layout='constrained')
g=ax.pcolormesh(X,Y,speed*(35/3.6),vmin=0,vmax=15,cmap='viridis',shading='auto')
ax.contour(X,Y,psi,levels=np.arange(-50,51,5),colors='white',linewidths=.55)
ax.set(xlim=(-115,115),ylim=(-36,36),aspect='equal',xlabel='mm',ylabel='mm',title='R5   /   Coupe elliptique simplifiée à 35 km/h • fluide parfait')
fig.colorbar(g,ax=ax,label='m/s')
fig.savefig(out/'flow.png',dpi=150)
# Projected area without mount, uncertain Cd. No viscous drag in potential solver.
A=.064*.0242
drag=[]
for k in (25,35,45):
    v=k/3.6
    drag.append([k,*[round(.5*1.225*A*cd*v**3,3) for cd in (.4,1.)]])
# Lumped thermal model and sinusoidal base excitation.
temp=[]
for h in (6,25,45):
    area=.019
    q=.462+.8*850*.064*.108
    G=(h+5)*area
    temp.append([h,round(30+q/G*(1-math.exp(-3600*G/130)),1)])
mass=.15
freq=math.sqrt(18000/mass)/(2*math.pi)
def transmission(f):
    r=f/freq
    return math.sqrt((1+(.2*r)**2)/((1-r*r)**2+(.2*r)**2))
assert 50<freq<60 and temp[0][1]>temp[-1][1]
rows=list(csv.reader((out/'budget.csv').open(),delimiter=';'))[1:]
totals=[sum(map(int,c)) for c in list(zip(*rows))[1:]]
assert all(0<int(a)<=int(b) and 0<int(c)<=int(d) for _,a,b,c,d in rows)
data=dict(cost_eur=totals,drag_W=drag,temperature_C=temp,frequency_Hz=round(freq,2),
          peak_at_natural_frequency=round(transmission(freq),2),drop_J=round(mass*9.81,3))
(out/'results.json').write_text(json.dumps(data,indent=2))
print(data)
