# Trim Bubu's belt in front of the buckle mid-plane, directly inside the normal 3MF (only object 4 of Bubu.model changes)
import zipfile,re,sys,numpy as np,manifold3d as mf,trimesh,shutil
src,dst=sys.argv[1],sys.argv[2]
z=zipfile.ZipFile(src); bub=z.read('3D/Objects/Bubu.model').decode()
objs={int(m.group(1)):(m.start(),m.end(),m.group(0)) for m in re.finditer(r'<object id="(\d+)".*?</object>',bub,re.S)}
def mesh_of(xml):
    vi=xml.index('<triangles>')
    V=np.array(re.findall(r'x="([^"]+)" y="([^"]+)" z="([^"]+)"',xml[:vi]),float)
    T=np.array(re.findall(r'v1="(\d+)" v2="(\d+)" v3="(\d+)"',xml[vi:]),np.int64); return V,T
def view(P,names):
    kb=P[1][0]; x0,x1,z0,z1=kb[:,0].min(),kb[:,0].max(),kb[:,2].min(),kb[:,2].max()
    xs=np.linspace(x0+0.03,x1-0.03,40); zs=np.linspace(z0+0.03,z1-0.03,30)
    O=np.array([[x,-60,zz] for zz in zs for x in xs]); D=np.tile([0,1,0],(len(O),1))
    best=np.full(len(O),1e9); who=np.zeros(len(O),int)
    for k,(V,T) in P.items():
        m=trimesh.Trimesh(V,T,process=False); loc,ir,it=m.ray.intersects_location(O,D,multiple_hits=False)
        for l,i in zip(loc,ir):
            if l[1]<best[i]: best[i]=l[1]; who[i]=k
    G=who.reshape(len(zs),len(xs))[::-1]
    return '\n'.join(''.join({1:'K',4:'B'}.get(c,'.') for c in r) for r in G)
P={k:mesh_of(objs[k][2]) for k in objs}
print('object vertex counts',{k:len(v[0]) for k,v in P.items()})
print('BEFORE (K=khoa, B=that lung, . = khac)'); print(view(P,None))
kb=P[1][0]; V,T=P[4]
ymid=(kb[:,1].min()+kb[:,1].max())/2
cut=mf.Manifold.cube((float(np.ptp(kb[:,0])+0.1),float(ymid+60),float(np.ptp(kb[:,2])+0.1))).translate((float(kb[:,0].min()-0.05),-60.0,float(kb[:,2].min()-0.05)))
m0=mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32))); m=m0-cut
mm=m.to_mesh(); V2=np.asarray(mm.vert_properties)[:,:3].astype(np.float64); T2=np.asarray(mm.tri_verts).astype(np.int64)
print('belt trimmed %.2f mm3, watertight %s'%(m0.volume()-m.volume(), trimesh.Trimesh(V2,T2,process=False).is_watertight))
P[4]=(V2,T2)
print('AFTER'); print(view(P,None))
old=objs[4][2]; head=old[:old.index('<mesh>')]
vs='\n'.join('<vertex x="%.5f" y="%.5f" z="%.5f"/>'%tuple(r) for r in V2)
ts='\n'.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t in T2)
new=head+f'<mesh>\n    <vertices>\n{vs}\n    </vertices>\n    <triangles>\n{ts}\n    </triangles>\n   </mesh>\n  </object>'
assert 'paint_color' not in old
bub2=bub[:objs[4][0]]+new+bub[objs[4][1]:]
zo=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=6)
for info in z.infolist():
    data=bub2.encode() if info.filename=='3D/Objects/Bubu.model' else z.read(info.filename)
    zo.writestr(info.filename,data)
zo.close(); print('wrote',dst)
