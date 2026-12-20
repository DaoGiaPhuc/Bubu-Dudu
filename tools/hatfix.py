# Keep the original Bubu hat design (fitted crown + original slouchy hat), only iron out the diagonal fold:
# morphological closing (fills the step where the folded flap edge sat on the hat) + light opening/smoothing.
import numpy as np, scipy.ndimage as ndi
RES=0.14
def load_head(shift,padx=12,padz=40):
    D=dict(np.load('cache/bubu_head2.npz')); x0=D['x0'].copy(); x0[0]+=shift; out={}
    for k in ['full','earless','ear']: out[k]=np.pad(D[k],((padx,0),(0,0),(0,padz)),mode='edge')
    # old hat distances must be real in the padding too (the hat reaches past the original grid on the left)
    import os, pickle, open3d as o3d
    fn=f'cache/oldhat_pad_{padx}_{padz}.npz'
    if not os.path.exists(fn):
        o,m=pickle.load(open('v2.pkl','rb')); oc=pickle.load(open('ocomps.pkl','rb')); B={v['name']:v for v in o.values()}
        v=B['Bubu_blue']; lab=oc['Bubu_blue']; X0=D['x0']; sh=D['full'].shape
        ax=[X0[0]+RES*np.arange(-padx,sh[0]),X0[1]+RES*np.arange(sh[1]),X0[2]+RES*np.arange(sh[2]+padz)]
        G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3).astype(np.float32)
        def scn(T): s=o3d.t.geometry.RaycastingScene(); s.add_triangles(o3d.core.Tensor(v['V'].astype(np.float32)),o3d.core.Tensor(T.astype(np.uint32))); return s
        q=o3d.core.Tensor(G); shp=(len(ax[0]),len(ax[1]),len(ax[2]))
        np.savez(fn,old_shell=scn(v['T'][lab==7]).compute_distance(q).numpy().reshape(shp),
                 old_solid=scn(v['T'][np.isin(lab,[8,9])]).compute_signed_distance(q).numpy().reshape(shp))
    E=np.load(fn); out['old_shell']=E['old_shell']; out['old_solid']=E['old_solid']
    x0[0]-=padx*RES; return out,x0,out['full'].shape
def rim_fade(x0,sh,shift,width=5.0):
    # distance to the opening rim of the original hat shell (that rim is the diagonal 'fold' line)
    from scipy.spatial import cKDTree
    import pickle
    o,m=pickle.load(open('v2.pkl','rb')); oc=pickle.load(open('ocomps.pkl','rb')); B={v['name']:v for v in o.values()}
    v=B['Bubu_blue']; T=v['T'][oc['Bubu_blue']==7]
    E=np.sort(np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1); u,c=np.unique(E,axis=0,return_counts=True); b=u[c==1]
    a=v['V'][b[:,0]]; bb=v['V'][b[:,1]]; t=np.linspace(0,1,40)[:,None,None]
    P=(a[None]*(1-t)+bb[None]*t).reshape(-1,3)+np.array([shift,0,0])
    ax=[x0[i]+RES*np.arange(sh[i]) for i in range(3)]
    G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3)
    d,_=cKDTree(P).query(G,distance_upper_bound=width+1); d=np.minimum(d,width+1).reshape(sh)
    return d
def smin(a,b,k):
    h=np.clip(0.5+0.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def closing_sdf(f,rc,ro):
    occ=f<0
    dil=ndi.distance_transform_edt(~occ)*RES<rc            # dilate
    occ=ndi.distance_transform_edt(dil)*RES>rc               # erode  -> closed
    if ro>0:
        ero=ndi.distance_transform_edt(occ)*RES>ro           # erode
        occ=ndi.distance_transform_edt(~ero)*RES<ro          # dilate -> opened
    out=ndi.distance_transform_edt(~occ)*RES-ndi.distance_transform_edt(occ)*RES
    return out.astype(np.float32)

def sm(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def old_hat_ramped(D,crown,x0,sh,shift,cx,cy,A=3.4,W=7.5):
    """Original slouchy hat as a filled solid (down to the fitted crown), whose surface eases into the crown
    near its opening rim instead of ending in a ledge (that ledge read as a diagonal fold)."""
    from scipy.spatial import cKDTree
    ax=[x0[i]+RES*np.arange(sh[i]) for i in range(3)]
    X,Y,Z=np.meshgrid(*ax,indexing='ij'); c=np.array([cx+shift,cy,46.0])
    dx,dy,dz=X-c[0],Y-c[1],Z-c[2]; r=np.sqrt(dx*dx+dy*dy+dz*dz)
    th=np.clip((np.degrees(np.arccos(np.clip(dz/np.maximum(r,1e-6),-1,1)))).astype(int),0,179)
    ph=((np.degrees(np.arctan2(dy,dx))+360)%360).astype(int)%360
    occ_old=(D['old_shell']<0.6)|(D['old_solid']<0)
    Rold=np.zeros((180,360)); np.maximum.at(Rold,(th[occ_old],ph[occ_old]),r[occ_old])
    occ_cr=crown<0; Rcr=np.zeros((180,360)); np.maximum.at(Rcr,(th[occ_cr],ph[occ_cr]),r[occ_cr])
    Rold=Rold*(ndi.grey_erosion((Rold>0).astype(np.uint8),size=(3,3),mode='wrap')>0)
    under=(r<=Rold[th,ph]-0.3)&(Rcr[th,ph]>0)&(D['full']>-1.5)&(X>-46+shift)   # the drooping tail keeps its own shape
    occ=occ_old|under; occ=ndi.binary_fill_holes(occ)
    f=(ndi.distance_transform_edt(~occ)-ndi.distance_transform_edt(occ))*RES
    # rim of the original hat opening, only where it is exposed above the head
    import pickle
    o,m=pickle.load(open('v2.pkl','rb')); oc=pickle.load(open('ocomps.pkl','rb')); B={v['name']:v for v in o.values()}
    v=B['Bubu_blue']; T=v['T'][oc['Bubu_blue']==7]
    E=np.sort(np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1); u,cn=np.unique(E,axis=0,return_counts=True); b=u[cn==1]
    t=np.linspace(0,1,30)[:,None,None]; P=(v['V'][b[:,0]][None]*(1-t)+v['V'][b[:,1]][None]*t).reshape(-1,3)+np.array([shift,0,0])
    idx=((P-x0)/RES).T; hd=ndi.map_coordinates(D['full'],idx,order=1)
    P=P[(hd>-2.5)&(P[:,0]>-55+shift)]
    G=np.stack([X,Y,Z],-1).reshape(-1,3); near=np.abs(f).reshape(-1)<W+4
    d=np.full(G.shape[0],W+1.0); d[near]=cKDTree(P).query(G[near],distance_upper_bound=W+1)[0]
    d=np.minimum(d,W+1).reshape(sh)
    return f+A*(1-sm(0,W,d)), occ
