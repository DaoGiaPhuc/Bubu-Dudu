import sys; sys.path.insert(0,'tools')
import numpy as np, pickle, open3d as o3d, scipy.ndimage as ndi, sys, time
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
RES=0.14
C=pickle.load(open('clean.pkl','rb'))
TAIL={'bubu':(np.array([0.0,11.6,14.0]),3.45),'dudu':(np.array([0.0,10.3,11.4]),3.35)}
def mc(f,x0,name,smooth=0.8,taubin=10,target=None):
    f=ndi.gaussian_filter(f,smooth) if smooth else f.copy()
    f[0,:,:]=f[-1,:,:]=f[:,0,:]=f[:,-1,:]=f[:,:,0]=f[:,:,-1]=1.0
    if f.min()>=0: print('EMPTY',name); return None
    v,t,_,_=marching_cubes(f,0.0,spacing=(RES,RES,RES)); v+=np.array(x0)
    mm=o3d.geometry.TriangleMesh(o3d.utility.Vector3dVector(v),o3d.utility.Vector3iVector(t[:,::-1].copy()))
    if taubin: mm=mm.filter_smooth_taubin(taubin)
    if target and len(t)>target: mm=mm.simplify_quadric_decimation(target)
    mm.remove_degenerate_triangles(); mm.remove_duplicated_vertices(); mm.remove_unreferenced_vertices()
    V=np.asarray(mm.vertices); T=np.asarray(mm.triangles)
    # orientation: make signed volume positive
    vol=np.einsum('ij,ij->i',V[T[:,0]],np.cross(V[T[:,1]],V[T[:,2]])).sum()/6
    if vol<0: T=T[:,::-1].copy()
    print(f'  {name}: {len(T)} tris, vol={abs(vol):.1f}, watertight={mm.is_watertight()}')
    return V,T
def axes(x0,sh):
    return np.meshgrid(*[x0[i]+RES*np.arange(sh[i]) for i in range(3)],indexing='ij')
def lobe(theta,centers,w,h): return h*sum(np.exp(-((np.angle(np.exp(1j*(theta-c))))/w)**2) for c in centers)
def build(name,P):
    t0=time.time(); out=[]; cx,cy=P['cx'],P['cy']
    D=np.load(f'cache/{name}_torso.npz'); x0=D['x0']; sh=tuple(D['shape'])
    X,Y,Z=axes(x0,sh); dfull=D['full']
    d=ndi.gaussian_filter(D['torso'],0.9/RES)          # smoothed torso-only distance -> fabric drapes over wrinkles
    th=np.arctan2(Y-cy,X-cx)
    tc,tr=TAIL[name]; tc=tc+[cx,cy,0]
    tailcut=tr+1.7-np.sqrt((X-tc[0])**2+(Y-tc[1])**2+(Z-tc[2])**2)   # >0 inside -> removed
    def shell(t,tin=1.4): return np.maximum(d-t,-dfull-tin)
    def zb(z0,z1): return np.maximum(z0-Z,Z-z1)
    # hand ownership from labelled triangles (computed only around the hands)
    HL=pickle.load(open('handlabel.pkl','rb'))[name]; BV,BT=C[name]['V'],C[name]['T']
    def scn(m):
        sc_=o3d.t.geometry.RaycastingScene(); sc_.add_triangles(o3d.core.Tensor(BV.astype(np.float32)),o3d.core.Tensor(BT[m].astype(np.uint32))); return sc_
    sH,sR,sG=scn(HL['hand']),scn(~HL['hand']),scn(HL['ring'])
    own=np.full(sh,-9.0,np.float32); dring=np.full(sh,9.0,np.float32)
    for c,R in HL['centres']:
        lo=np.maximum(((c-9-x0)/RES).astype(int),0); hi=np.minimum(((c+9-x0)/RES).astype(int),np.array(sh)-1)
        sl=tuple(slice(lo[i],hi[i]+1) for i in range(3))
        q=np.stack([X[sl].ravel(),Y[sl].ravel(),Z[sl].ravel()],1).astype(np.float32); qt=o3d.core.Tensor(q)
        dh=sH.compute_distance(qt).numpy(); dr=sR.compute_distance(qt).numpy(); dg=sG.compute_distance(qt).numpy()
        own[sl]=np.maximum(own[sl],(dr-dh).reshape(own[sl].shape)); dring[sl]=np.minimum(dring[sl],dg.reshape(own[sl].shape))
    own=ndi.gaussian_filter(own,0.3/RES)
    handcut=own                     # >0 = closer to hand skin than to anything else -> no fabric
    t=P['t_suit']
    suit=np.maximum.reduce([shell(t),zb(P['z_hem']+0.6,P['z_neck']),handcut,tailcut])
    out.append(('Ao (xanh)','BL',mc(suit,x0,'suit',target=150000)))
    cw=0.35 if name=='bubu' else 0.6
    cuff=np.maximum.reduce([dring-(t+cw),-dfull-1.4,own-(cw+0.1)]) if name!='bubu' else np.maximum(dring-(t+cw),-dfull-1.4)
    cuff=np.maximum(cuff,zb(P['z_hem'],P['z_neck']))
    out.append(('Co_tay_ao (trang)','W',mc(cuff,x0,'cuffs',target=40000)))
    zc=P['z_belt']; kz=int(round((zc-x0[2])/RES)); sl=(dfull[:,:,kz]<0)&(tailcut[:,:,kz]<-1.0)
    rr=np.hypot(X[:,:,kz]-cx,Y[:,:,kz]-cy); tt=np.arctan2(Y[:,:,kz]-cy,X[:,:,kz]-cx)
    bins=np.linspace(-np.pi,np.pi,361); Rm=np.zeros(360)
    bi=np.clip(np.digitize(tt[sl],bins)-1,0,359); np.maximum.at(Rm,bi,rr[sl])
    Rm=ndi.uniform_filter1d(ndi.maximum_filter1d(Rm,5,mode='wrap'),5,mode='wrap')
    Rth=np.interp(th,(bins[:-1]+bins[1:])/2,Rm,period=2*np.pi)
    radclamp=np.hypot(X-cx,Y-cy)-(Rth+t+0.85+0.35)
    belt=np.maximum.reduce([shell(t+0.85),np.abs(Z-zc)-1.25,handcut,tailcut,radclamp])
    out.append(('That_lung (den)','K',mc(belt,x0,'belt',smooth=0.6,target=60000)))
    zh=P['z_hem']+1.15; prof=np.sqrt(np.clip(1-((Z-zh)/1.2)**2,0,1))
    hem=np.maximum.reduce([d-(t+0.25+1.25*prof),-dfull-1.4,zb(P['z_hem'],P['z_hem']+2.4),handcut])
    out.append(('Gau_ao_long (trang)','W',mc(hem,x0,'hem',target=80000)))
    zl=P['z_neck']-1.5-lobe(th,[-np.pi/2-0.5,-np.pi/2+0.5],0.45,P.get('collar_drop',1.9))
    edge=np.sqrt(np.clip((Z-zl)/0.9,0,1))
    dc=ndi.gaussian_filter(D['torso'],1.2/RES)
    collar=np.maximum.reduce([np.maximum(dc-(t+0.15+0.6*edge),-dfull-1.4),zl-Z,Z-(P['z_neck']+0.4),handcut])
    out.append(('Co_ao (trang)','W',mc(collar,x0,'collar',target=60000)))
    btn=np.full(d.shape,9.0,np.float32); ys=Y[0,:,0]
    for (bx,bz) in P['buttons']:
        i=int(round((bx-x0[0])/RES)); k=int(round((bz-x0[2])/RES)); col=d[i,:,k]
        j=np.where((col<t)&(ys<cy))[0].min(); py=ys[j]
        btn=np.minimum(btn,np.sqrt((X-bx)**2+(Y-py-0.2)**2+((Z-bz)/0.9)**2)-0.85)
    out.append(('Nut_ao (trang)','W',mc(btn,x0,'buttons',smooth=0.6)))
    i=int(round((P['buckle_x']-x0[0])/RES)); k=int(round((zc-x0[2])/RES)); col=d[i,:,k]
    P['belt_front_y']=float(ys[np.where((col<t+0.85)&(ys<cy))[0].min()])
    print(name,'torso done',round(time.time()-t0),'s')
    del D,dfull,d,X,Y,Z
    # ---------- head ----------
    if name=='bubu':
        from hatfix import load_head,smin,old_hat_ramped
        SH=pickle.load(open('reshape.pkl','rb'))['bubu_shift']; sv=np.array([SH,0,0])
        D,x0,sh=load_head(SH); X,Y,Z=axes(x0,sh)
    else:
        D=np.load(f'cache/{name}_head.npz'); x0=D['x0']; sh=tuple(D['shape']); X,Y,Z=axes(x0,sh)
    if name=='bubu':
        H=P['hat']; n=np.array(H['n'])/np.linalg.norm(H['n']); p0=np.array(H['p0'])+sv
        de=D['earless']; dfull=D['full']
        pl=(X-p0[0])*n[0]+(Y-p0[1])*n[1]+(Z-p0[2])*n[2]
        crown=np.maximum.reduce([ndi.gaussian_filter(de,0.4/RES)-H['t'],-dfull-1.5,-pl])
        # original slouchy hat kept; filled down to the crown and eased into it near its old opening rim
        # (that rim used to stand ~2.5 mm proud of the crown and read as a diagonal fold)
        hs,_=old_hat_ramped(D,crown,x0,sh,SH,cx,cy,A=3.8,W=11.0)
        crown=ndi.gaussian_filter(smin(crown,hs,2.2),0.45/RES)
        crown=np.maximum.reduce([crown,-dfull-1.5,np.where(X>cx+SH,0.15-D['ear'],-50.0)])
        cx=cx+SH
        out.append(('Mu_om_dau (xanh)','BL',mc(crown,x0,'hat crown',target=120000)))
        # fur brim: rounded roll hugging the skull around the hat opening, ears excluded
        ang=np.arctan2(Y-cy,X-cx)
        rb=H['r_brim']*(1+0.07*np.sin(16*ang)+0.035*np.sin(41*ang+1.0))
        ell=np.sqrt(((de-(H['t']+0.55))/1.55)**2+((pl-0.4)/rb)**2)-1.0   # elliptic roll section
        brim=np.maximum(ell*rb,0.15-D['ear'])
        out.append(('Vien_long_mu (trang)','W',mc(brim,x0,'brim',target=140000)))
    else:
        Hb=P['band']; n=np.array(Hb['n'])/np.linalg.norm(Hb['n']); p0=np.array(Hb['p0']); dfull=D['full']
        pl=(X-p0[0])*n[0]+(Y-p0[1])*n[1]+(Z-p0[2])*n[2]
        band=np.maximum.reduce([dfull-Hb['t'],-dfull-1.2,np.abs(pl)-Hb['w']/2,Hb['zlo']-Z])
        out.append(('Bang_do (xanh)','BL',mc(band,x0,'headband',target=60000)))
    return out,P
if __name__=='__main__':
    PS=pickle.load(open('gparams.pkl','rb'))
    PS['bubu']['hat']['r_brim']=2.3; PS['bubu']['hat'].update(tail=[(-37,0.5,58),(-40,0.5,71),(-56,-0.5,66),(-60,-0.8,45)],tail_r0=9.5,tail_r1=3.4); PS['bubu']['hat']['t']=1.0; PS['dudu']['band']['zlo']=50.3
    names=sys.argv[1:] or ['bubu','dudu']
    try: res=pickle.load(open('garments2.pkl','rb'))
    except Exception: res={}
    for name in names: res[name]=build(name,PS[name])
    pickle.dump(res,open('garments2.pkl','wb'))
