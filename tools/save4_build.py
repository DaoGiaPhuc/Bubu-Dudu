# save branch: big design, garland removed, only the 4 filaments loaded in the AMS
#   1 white  2 blue  3 black  4 yellow ; every other colour prints white and is hand-painted afterwards
import pickle,numpy as np,manifold3d as mf
D=pickle.load(open('big/parts3.pkl','rb'))
MAP={1:1,2:2,3:3,4:4,5:1,6:1,7:1,8:1,9:1}
NAMES={5:'to hong',6:'to nau',8:'to cam',9:'to nau dam'}
def M(V,T): return mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
def mesh(m):
    mm=m.to_mesh(); return np.asarray(mm.vert_properties)[:,:3].astype(np.float64),np.asarray(mm.tri_verts).astype(np.int64)
def remap(p):
    q=dict(p); e0=p['ext']; q['ext']=MAP[e0]
    if p['name'].startswith('Tam_lot'): pass
    elif e0 in NAMES and '(' in p['name']: q['name']=p['name'].split('(')[0].strip()+f' (in trang - {NAMES[e0]})'
    elif e0 in NAMES: q['name']=p['name']+f' (in trang - {NAMES[e0]})'
    if p['paint'] is not None:
        pa=np.array([0 if v==0 else MAP[int(v)] for v in p['paint']]); pa[pa==q['ext']]=0
        q['paint']=pa if pa.any() else None
    return q
# ---- Dudu without the garland
dud=[p for p in D['dudu'] if not p['name'].startswith(('Day_den','Bong_den'))]
out=[]
kb=[p for p in dud if p['name'].startswith('Khoa_that_lung')][0]['V']
for p in dud:
    q=dict(p)
    if p['name'].startswith('That_lung'):
        # the belt bulged in front of the buckle's left bar (was hidden by a bulb): trim it back
        ymid=(kb[:,1].min()+kb[:,1].max())/2
        cut=mf.Manifold.cube((float(np.ptp(kb[:,0])+0.1),float(ymid+60),float(np.ptp(kb[:,2])+0.1))).translate((float(kb[:,0].min()-0.05),-60.0,float(kb[:,2].min()-0.05)))
        m=M(p['V'],p['T'])-cut; q['V'],q['T']=mesh(m); q['paint']=None
        print('belt trimmed %.2f mm3'%(M(p['V'],p['T']).volume()-m.volume()))
    if p['name'].startswith('Tam_lot'):
        cs=[c for c in M(p['V'],p['T']).decompose() if abs(np.mean(np.array(c.bounding_box())[[0,3]]))<25]
        m=cs[0]
        for c in cs[1:]: m=m+c
        q['V'],q['T']=mesh(m); print('Dudu pad: kept',len(cs),'feet pads (garland tip pads removed)')
    out.append(q)
dud=out
O=[]
for o in D['objects']:
    name,parts,plate,pos,kind=o
    if name=='Dudu': parts=dud
    O.append((name,[remap(p) for p in parts],plate,pos,kind))
FIL=[('Trắng','#F4EEE4'),('Xanh dương','#1E9BD7'),('Đen','#141414'),('Vàng','#F2D21B')]
N=dict(D); N['objects']=O; N['FIL']=FIL; N['PAUSES']={1:[],2:[]}
N['SCHED']={pl:{s:[(0.0,s)] for s in (1,2,3,4)} for pl in (1,2)}
N['bubu']=O[[o[0] for o in O].index('Bubu')][1]; N['dudu']=O[[o[0] for o in O].index('Dudu')][1]
pickle.dump(N,open('s4/parts4.pkl','wb'))
for name,parts,plate,pos,kind in O:
    cols=set()
    for p in parts:
        cols.add(p['ext'])
        if p['paint'] is not None: cols|=set(np.unique(p['paint']).tolist())-{0}
    print(name,'plate',plate,'parts',len(parts),'colours',sorted(cols))
    for p in parts:
        if 'to ' in p['name']: print('   ',p['name'])
# ---- Bubu right ear: hidden core slab z85.80-86.60 (blue) shows as a dot at the top of the black ear (already in big) -> make it black
N=pickle.load(open('s4/parts4.pkl','rb'))
for o in N['objects']:
    if o[0]=='Bubu':
        for p in o[1]:
            if p['name'].startswith('Bubu_than_trong_ao z85.80'):
                p['ext']=3; p['name']='Bubu_than_trong_ao z85.80-86.60 (den, bi che - trung mau tai)'; print('core recoloured black:',p['name'])
N['bubu']=[o for o in N['objects'] if o[0]=='Bubu'][0][1]
pickle.dump(N,open('s4/parts4.pkl','wb'))

# ---- single plate (no pauses, 4 colours): Bubu + Dudu + both bases on plate 1; free right column for the prime tower
D4=pickle.load(open('s4/parts4.pkl','rb'))
POS1={'Bubu':(60,150),'Dudu':(150,150),'De_Bubu':(45,55),'De_Dudu':(125,55)}
D4['objects']=[(n,p,1,POS1[n],k) for n,p,pl,_,k in D4['objects']]
D4['PAUSES']={1:[]}; D4['PLATE_NAMES']={1:'Bubu + Dudu + 2 de'}
pickle.dump(D4,open('s4/parts4_1.pkl','wb'))
# then: PARTS=parts4_1.pkl python3 tools/write3mf2.py out4_1.3mf w/plate_all.png
