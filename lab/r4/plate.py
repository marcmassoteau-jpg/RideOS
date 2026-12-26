"""Kirchhoff-Love plate, simply supported, N and mm. scikit-fem 13."""
from skfem import MeshTri, Basis, ElementTriMorley, BilinearForm, LinearForm, solve, condense
from skfem.helpers import dd, ddot, trace
import numpy as np
from pathlib import Path
from matplotlib import pyplot as plt
out=Path(__file__).parent
E,nu,t,p=70000.,.23,1.,.00981
D=E*t**3/(12*(1-nu**2))
@BilinearForm
def bend(u,v,w):
    return D*((1-nu)*ddot(dd(u),dd(v))+nu*trace(dd(u))*trace(dd(v)))
@LinearForm
def load(v,w):
    return p*v
rows=[]
for n in (6,12,24,48):
    mesh=MeshTri.init_tensor(np.linspace(0,36,n+1),np.linspace(0,60,5*n//3+1))
    b=Basis(mesh,ElementTriMorley())
    x=solve(*condense(bend.assemble(b),load.assemble(b),D=b.get_dofs().all(['u'])))
    v=x[b.nodal_dofs[0]]
    H=b.interpolate(x).hess[:,:,:,0]
    stress=E*t/(2*(1-nu**2))*((1-nu)*H+nu*np.eye(2)[:,:,None]*np.trace(H))
    s=np.abs(np.linalg.eigvalsh(stress.transpose(2,0,1))).max(axis=1)
    rows.append((mesh.nelements,v.max()*1000,s.max()))
ref=sum(16*p*np.sin(i*np.pi/2)*np.sin(j*np.pi/2)/(D*np.pi**6*i*j*((i/36)**2+(j/60)**2)**2) for i in range(1,80,2) for j in range(1,80,2))
print(rows,ref*1000)
assert abs(v.max()/ref-1)<.01
np.savetxt(out/'mesh.csv',rows,delimiter=',',header='triangles,um,MPa',fmt=['%d','%.6f','%.6f'])
fig,axes=plt.subplots(1,2,figsize=(9,6),layout='constrained')
for ax,z,title in zip(axes,[v*1000,s],['Flèche  /  µm','Contrainte principale absolue  /  MPa']):
    plot=ax.tripcolor(*mesh.p,mesh.t.T,z,cmap='magma')
    ax.set(aspect='equal',xlabel='mm',title=title)
    fig.colorbar(plot,ax=ax,shrink=.78)
fig.suptitle('RideOS   /   R4      •      Verre 1 mm    ·    Appuis simples    ·    9,81 kPa')
fig.savefig(out/'plate.png',dpi=170)
