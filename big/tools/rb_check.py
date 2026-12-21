# Read back every mesh object in a 3MF and check closed 2-manifold + positive volume + bed bounds.
import zipfile,re,numpy as np,sys,collections
zf=zipfile.ZipFile(sys.argv[1]); bad=0; n=0
ms=zf.read('Metadata/model_settings.config').decode()
pname=dict((int(a),b) for a,b in re.findall(r'<part id="(\d+)"[^>]*>\s*<metadata key="name" value="([^"]*)"',ms))
main=zf.read('3D/3dmodel.model').decode()
items={int(a):np.array(list(map(float,b.split()[-3:]))) for a,b in re.findall(r'<item objectid="(\d+)"[^>]*transform="([^"]*)"',main)}
comp={int(c):int(o) for o,body in re.findall(r'<object id="(\d+)"[^>]*>\s*<components>(.*?)</components>',main,re.S) for c in re.findall(r'objectid="(\d+)"',body)}
for name in zf.namelist():
    if not name.startswith('3D/Objects/'): continue
    data=zf.read(name)
    for m in re.finditer(rb'<object id="(\d+)"(.*?)</object>',data,re.S):
        cid=int(m.group(1)); seg=m.group(2); vi=seg.index(b'<triangles')
        V=np.array(re.findall(rb'x="([^"]+)" y="([^"]+)" z="([^"]+)"',seg[:vi]),np.float64)
        T=np.array(re.findall(rb'v1="(\d+)" v2="(\d+)" v3="(\d+)"',seg[vi:]),np.int64)
        e=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1)
        _,cnt=np.unique(e,axis=0,return_counts=True)
        a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]]; vol=np.einsum('ij,ij->i',a,np.cross(b,c)).sum()/6
        W=V+items[comp[cid]]
        if W[:,0].min()>256: W=W-[307.2,0,0]   # Bambu lays plate 2 out at x+307.2 (1.2 x 256 bed)
        ok=(cnt==2).all() and vol>0
        inbed=W[:,0].min()>=0 and W[:,0].max()<=256 and W[:,1].min()>=0 and W[:,1].max()<=256 and W[:,2].min()>=-1e-3
        n+=1; bad+= (not ok) or (not inbed)
        print(f"{pname.get(cid,cid)[:40]:40s} tris={len(T):7d} edges!=2:{(cnt!=2).sum():3d} vol={vol:9.1f} bed={'ok' if inbed else 'OUT'} x[{W[:,0].min():.0f},{W[:,0].max():.0f}] y[{W[:,1].min():.0f},{W[:,1].max():.0f}]")
print('objects',n,'bad',bad)
