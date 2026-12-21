# Audit 1: mesh integrity per part, part overlaps, triangle counts
import numpy as np, pickle, trimesh, manifold3d as mf
D=pickle.load(open(__import__('os').environ.get('PARTS','parts2.pkl'),'rb')); FIL=D['FIL']
tot=0
for n,parts in [('bubu',D['bubu']),('dudu',D['dudu']),('base_bubu',D['bases']['bubu']),('base_dudu',D['bases']['dudu'])]:
    print('==',n)
    Ms=[]
    for p in parts:
        V,T=p['V'],p['T']; tot+=len(T)
        m=trimesh.Trimesh(V,T,process=False)
        tri=V[T]; area=0.5*np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)
        e=np.sort(np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),axis=1); _,cnt=np.unique(e,axis=0,return_counts=True)
        try:
            M=mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32))); st=str(M.status()).split('.')[-1]
        except Exception as ex: M=None; st='EXC '+str(ex)[:40]
        Ms.append((p,M))
        print(f"  {p['name'][:28]:28s} F{p['ext']} tris={len(T):8d} wt={m.is_watertight!s:5s} wind={m.is_winding_consistent!s:5s} vol={m.volume:9.1f} degen(<1e-10)={int((area<1e-10).sum()):4d} tiny(<1e-6)={int((area<1e-6).sum()):5d} edge!=2:{int((cnt!=2).sum())} manifold={st} genus={M.genus() if M is not None and st=='NoError' else '-'}")
    # pairwise overlaps between different-filament parts
    for i in range(len(Ms)):
        for j in range(i+1,len(Ms)):
            a,b=Ms[i],Ms[j]
            if a[1] is None or b[1] is None: continue
            ba,bb=a[1].bounding_box(),b[1].bounding_box()
            if any(ba[k]>bb[k+3] or bb[k]>ba[k+3] for k in range(3)): continue
            v=(a[1]^b[1]).volume()
            if v>0.5: print(f"    overlap {a[0]['name'][:22]} (F{a[0]['ext']}) x {b[0]['name'][:22]} (F{b[0]['ext']}): {v:.1f} mm3")
print('total triangles',tot)
