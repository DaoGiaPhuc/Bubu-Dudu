# Independent reader of the produced Bambu 3MF: parses components, model_settings extruders, paint_color, pauses.
import zipfile, re, numpy as np, sys, json, collections, pickle
sys.path.insert(0,'tools'); from refpaint import decode
zf=zipfile.ZipFile(sys.argv[1]); outdir=sys.argv[2]
ms=zf.read('Metadata/model_settings.config').decode()
pext={int(a):int(b) for a,b in re.findall(r'<part id="(\d+)"[^>]*>\s*<metadata key="name" value="[^"]*"/>\s*<metadata key="matrix" value="[^"]*"/>\s*<metadata key="extruder" value="(\d+)"/>',ms)}
pname=dict((int(a),b) for a,b in re.findall(r'<part id="(\d+)"[^>]*>\s*<metadata key="name" value="([^"]*)"',ms))
main=zf.read('3D/3dmodel.model').decode()
items={int(a):tuple(map(float,b.split()[-3:])) for a,b in re.findall(r'<item objectid="(\d+)"[^>]*transform="([^"]*)"',main)}
objs={}
for oid,body in re.findall(r'<object id="(\d+)"[^>]*>\s*<components>(.*?)</components>',main,re.S):
    objs[int(oid)]=[(p,int(c)) for p,c in re.findall(r'p:path="([^"]*)" objectid="(\d+)"',body)]
plates=[(pl,oid) for blk in re.findall(r'<plate>(.*?)</plate>',ms,re.S) for pl in re.findall(r'plater_id" value="(\d+)"',blk) for oid in re.findall(r'object_id" value="(\d+)"',blk)]
FIL=pickle.load(open('parts2.pkl','rb'))['FIL']
res={}; PG={}; FIGDONE={}
for plate,oid in plates:
    oid=int(oid); tx=items[oid]; groups=PG.setdefault(plate,collections.defaultdict(list)); zr=collections.defaultdict(lambda:[1e9,-1e9])
    cache={}
    for path,cid in objs[oid]:
        if path not in cache: cache[path]=zf.read(path.lstrip('/'))
        data=cache[path]; s=data.index(f'<object id="{cid}"'.encode()); e=data.index(b'</object>',s); seg=data[s:e]
        vi=seg.index(b'<triangles')
        V=np.array(re.findall(rb'x="([^"]+)" y="([^"]+)" z="([^"]+)"',seg[:vi]),np.float64)+np.array(tx)
        tr=re.findall(rb'v1="(\d+)" v2="(\d+)" v3="(\d+)"(?: paint_color="([0-9A-F]+)")?',seg[vi:])
        T=np.array([t[:3] for t in tr],np.int64)
        st=np.array([ (max((d:=decode(t[3].decode())),key=d.get) if t[3] else 0) for t in tr])
        st[st==0]=pext[cid]
        for f in np.unique(st):
            Tf=T[st==f]; groups[int(f)].append((V,Tf)); z=V[Tf][:,:,2]
            zr[(int(f),pname[cid])]=[float(z.min()),float(z.max())]
    res[f'{plate}/{oid}']=dict(groups={f:len(sum([list(t) for _,t in g],[])) for f,g in groups.items()},zr={f'{k[0]}|{k[1]}':v for k,v in zr.items() if isinstance(k,tuple)},tx=tx)
    # export for renderer
    sys.path.insert(0,'render'); from export import export
    G=[]
    for f,g in groups.items():
        for i,(V,T) in enumerate(g): G.append((f'f{f}_{i}',FIL[f-1][1],V.astype(np.float32),T))
    export(G,f'{outdir}/plate{plate}')
    if plate not in FIGDONE:      # first object on the plate = the figure: a figure-only scene for close-up renders
        FIGDONE[plate]=1; export(G,f'{outdir}/plate{plate}fig')
print(json.dumps(res,indent=1,ensure_ascii=False))
print(zf.read('Metadata/custom_gcode_per_layer.xml').decode())
