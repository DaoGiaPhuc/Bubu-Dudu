# Preview scenes: figure seated on its base, exploded view, and a section through the peg joints.
import numpy as np, pickle, sys
sys.path.insert(0,'render'); sys.path.insert(0,'tools'); from export import export; import base as BASE
D=pickle.load(open('parts2.pkl','rb')); FIL=D['FIL']
def groups(parts,dz,off=(0,0)):
    G=[]
    for p in parts:
        V=(p['V']+np.array([off[0],off[1],dz])).astype(np.float32); T=p['T']
        pa=np.full(len(T),p['ext']) if p['paint'] is None else np.where(p['paint']==0,p['ext'],p['paint'])
        for f in np.unique(pa): G.append((f'f{f}',FIL[f-1][1],V,T[pa==f]))
    return G
for n in ('bubu','dudu'):
    export(groups(D[n],BASE.BASE_T)+groups(D['bases'][n],0,D['base_off'][n]),f'render/asm_{n}')
    export(groups(D[n],BASE.BASE_T+22)+groups(D['bases'][n],0,D['base_off'][n]),f'render/exp_{n}')
    export(groups(D[n],0),f'render/fig_{n}'); export(groups(D['bases'][n],0,D['base_off'][n]),f'render/base_{n}')
# section through both feet (plane through the two hole centres)
import trimesh
from PIL import Image, ImageDraw
S=45; W,H=int(48*S),int(9*S)
out=Image.new('RGB',(W,2*H+20),'white')
for k,n in enumerate(('bubu','dudu')):
    im=Image.new('RGB',(W,H),'white'); dr=ImageDraw.Draw(im)
    for gx in range(-24,25,2): dr.line([((gx+24)*S,0),((gx+24)*S,H)],fill=(235,235,235))
    for gz in range(0,9,1): dr.line([(0,H-(gz+0.5)*S),(W,H-(gz+0.5)*S)],fill=(235,235,235))
    body=[p for p in D[n] if p['name'].endswith('_than')][0]; bp=dict(D['bases'][n][0]); bp['V']=bp['V']+np.array([*D['base_off'][n],0]); ft=D['feet'][n]; y0=np.mean([(f['y0']+f['y1'])/2 for f in ft])
    for V,T,dz,col in [(body['V'],body['T'],BASE.BASE_T,(200,200,200) if n=='bubu' else (195,126,90)),(bp['V'],bp['T'],0,(30,30,30))]:
        m=trimesh.Trimesh(V+np.array([0,0,dz]),T,process=False); sec=m.section(plane_origin=(0,y0,0),plane_normal=(0,1,0))
        if sec is None: continue
        for e in sec.discrete:
            pts=[((x+24)*S,H-(z+0.5)*S) for x,y,z in e]
            if len(pts)>2: dr.polygon(pts,outline=(0,0,0),fill=col)
    out.paste(im,(0,k*(H+20)))
out.save('qc9/section.png'); print('ok')
