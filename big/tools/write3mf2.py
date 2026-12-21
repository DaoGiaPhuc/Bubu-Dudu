import numpy as np, pickle, zipfile, uuid, sys, os
D=pickle.load(open(os.environ.get('PARTS','parts2.pkl'),'rb')); FIL=D['FIL']
OUT=sys.argv[1]
def enc(s): return '' if s==0 else (format(s<<2,'X') if s<3 else format(s-3,'X')+'C')
def mesh_xml(oid,p):
    V=p['V'];T=p['T']
    vs='\n'.join('<vertex x="%.5f" y="%.5f" z="%.5f"/>'%tuple(r) for r in V)
    if p['paint'] is None:
        ts='\n'.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t in T)
    else:
        P=[enc(int(s)) for s in p['paint']]
        ts='\n'.join(('<triangle v1="%d" v2="%d" v3="%d" paint_color="%s"/>'%(t[0],t[1],t[2],c)) if c else '<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t,c in zip(T,P))
    return f'  <object id="{oid}" p:UUID="{uuid.uuid4()}" type="model">\n   <mesh>\n    <vertices>\n{vs}\n    </vertices>\n    <triangles>\n{ts}\n    </triangles>\n   </mesh>\n  </object>\n'
HDR='<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p">\n'
STRIDE=256*1.2
objs=[(o[0],o[1],o[2],o[3]) for o in D['objects']] if 'objects' in D else [('Bubu',D['bubu'],1,(128,128)),('Dudu',D['dudu'],2,(128+STRIDE,128))]
KIND={o[0]:o[4] for o in D.get('objects',[])}
z=zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED,compresslevel=6)
nid=1; main_objs=[]; settings=[]; rels=[]
for name,parts,plate,(px,py) in objs:
    path=f'3D/Objects/{name}.model'
    body=HDR+' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n'
    comps=[]
    for p in parts:
        body+=mesh_xml(nid,p); comps.append((nid,p)); nid+=1
    body+=' </resources>\n <build/>\n</model>\n'
    z.writestr(path,body); rels.append(path)
    oid=nid; nid+=1
    main_objs.append((oid,name,path,comps,plate,px,py))
# main model
mm=HDR+''.join(f' <metadata name="{k}">{v}</metadata>\n' for k,v in [('Application','BambuStudio-02.04.00.70'),('BambuStudio:3mfVersion','1'),('Title','Bubu Dudu keychain - P2S AMS'),('CreationDate','2026-12-19'),('ModificationDate','2026-12-19')])
mm+=' <resources>\n'
for oid,name,path,comps,plate,px,py in main_objs:
    mm+=f'  <object id="{oid}" p:UUID="{uuid.uuid4()}" type="model">\n   <components>\n'
    for cid,p in comps: mm+=f'    <component p:path="/{path}" objectid="{cid}" p:UUID="{uuid.uuid4()}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n'
    mm+='   </components>\n  </object>\n'
mm+=f' </resources>\n <build p:UUID="{uuid.uuid4()}">\n'
for oid,name,path,comps,plate,px,py in main_objs:
    mm+=f'  <item objectid="{oid}" p:UUID="{uuid.uuid4()}" transform="1 0 0 0 1 0 0 0 1 {px:.4f} {py:.4f} 0" printable="1"/>\n'
mm+=' </build>\n</model>\n'
z.writestr('3D/3dmodel.model',mm)
z.writestr('3D/_rels/3dmodel.model.rels','<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'+''.join(f' <Relationship Target="/{r}" Id="rel-{i+1}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n' for i,r in enumerate(rels))+'</Relationships>\n')
z.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n <Relationship Target="/Metadata/plate_1.png" Id="rel-2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail"/>\n</Relationships>\n')
z.writestr('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n <Default Extension="png" ContentType="image/png"/>\n <Default Extension="gcode" ContentType="text/x.gcode"/>\n <Default Extension="config" ContentType="text/xml"/>\n <Default Extension="xml" ContentType="text/xml"/>\n</Types>\n')
# model_settings with per-object print overrides (safe subset)
OVR=[('layer_height','0.16'),('enable_support','1'),('support_type','tree(auto)'),('support_threshold_angle','30'),('seam_position','back'),('wall_loops','3'),('sparse_infill_density','15%'),('brim_type','no_brim'),('bridge_no_support','1')]
OVR_BASE=[('layer_height','0.16'),('enable_support','0'),('seam_position','back'),('wall_loops','3'),('sparse_infill_density','20%'),('brim_type','no_brim'),('flush_into_infill','1')]
ms='<?xml version="1.0" encoding="UTF-8"?>\n<config>\n'
for oid,name,path,comps,plate,px,py in main_objs:
    ms+=f'  <object id="{oid}">\n    <metadata key="name" value="{name}"/>\n    <metadata key="extruder" value="{comps[-1][1]["ext"]}"/>\n'
    for k,v in (OVR_BASE if KIND.get(name)=='base' else OVR): ms+=f'    <metadata key="{k}" value="{v}"/>\n'
    for cid,p in comps:
        ms+=f'    <part id="{cid}" subtype="normal_part">\n      <metadata key="name" value="{p["name"]}"/>\n      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n      <metadata key="extruder" value="{p["ext"]}"/>\n      <mesh_stat edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n    </part>\n'
    ms+='  </object>\n'
for pl in sorted({m[4] for m in main_objs}):
    on=[m for m in main_objs if m[4]==pl]
    ms+=f'  <plate>\n    <metadata key="plater_id" value="{pl}"/>\n    <metadata key="plater_name" value="{D.get("PLATE_NAMES",{}).get(pl,on[0][1])}"/>\n    <metadata key="locked" value="false"/>\n    <metadata key="thumbnail_file" value="Metadata/plate_{pl}.png"/>\n'
    for oid,name,path,comps,plate,px,py in on:
        ms+=f'    <model_instance>\n      <metadata key="object_id" value="{oid}"/>\n      <metadata key="instance_id" value="0"/>\n      <metadata key="identify_id" value="{100+oid}"/>\n    </model_instance>\n'
    ms+='  </plate>\n'
ms+='  <assemble>\n'+''.join(f'   <assemble_item object_id="{oid}" instance_id="0" transform="1 0 0 0 1 0 0 0 1 {px:.4f} {py:.4f} 0" offset="0 0 0" />\n' for oid,name,path,comps,plate,px,py in main_objs)+'  </assemble>\n</config>\n'
z.writestr('Metadata/model_settings.config',ms)
# pauses
def lay(zv,ext,col,msg): return f'<layer top_z="{zv}" type="1" extruder="{ext}" color="{col}" extra="{msg}" gcode="M400 U1"/>\n'
cg='<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_layer>\n<plate>\n<plate_info id="1"/>\n'
for i_,pl in enumerate(sorted(D['PAUSES'])):
    if i_>0: cg+=f'<mode value="MultiExtruder"/>\n</plate>\n<plate>\n<plate_info id="{pl}"/>\n'
    for zv,swaps,msg in D['PAUSES'][pl]:
        e=list(swaps.values())[-1]; cg+=lay(zv,e,FIL[e-1][1],msg)
cg+='<mode value="MultiExtruder"/>\n</plate>\n</custom_gcodes_per_layer>\n'
z.writestr('Metadata/custom_gcode_per_layer.xml',cg)
for i,f in enumerate(sys.argv[2:],1): z.write(f,'Metadata/plate_%d.png'%i)   # thumbnails must be named plate_<n>.png
z.close(); print('wrote',OUT,os.path.getsize(OUT)/1e6,'MB')
