# save branch v2: two separate files (two print runs), each with 4 filaments, no pauses, garland removed
#   Bubu file: 1 white 2 blue 3 black 4 PINK   (yellow buckle prints white -> paint gold)
#   Dudu file: 1 white 2 blue 3 black 4 BROWN  (antlers, ear inner, cheeks, buckle print brown -> optional paint)
import pickle,numpy as np,manifold3d as mf
D=pickle.load(open('big/parts3.pkl','rb'))
MAPS={'Bubu':{1:1,2:2,3:3,4:1,5:4,6:1,7:1,8:1,9:1},
      'Dudu':{1:1,2:2,3:3,4:1,5:1,6:4,7:1,8:4,9:4}}
# label: (who, original colour) -> name suffix
LAB={('Bubu',4):'in trang - to vang',('Dudu',6):'nau',('Dudu',9):'in nau - co the to nau dam'}
FILS={'Bubu':[('Trắng','#F4EEE4'),('Xanh dương','#1E9BD7'),('Đen','#141414'),('Hồng','#F4B1A7')],
      'Dudu':[('Trắng','#F4EEE4'),('Xanh dương','#1E9BD7'),('Đen','#141414'),('Nâu','#C37E5A')]}
def M(V,T): return mf.Manifold(mf.Mesh(vert_properties=np.ascontiguousarray(V,np.float32),tri_verts=np.ascontiguousarray(T,np.uint32)))
def mesh(m):
    mm=m.to_mesh(); return np.asarray(mm.vert_properties)[:,:3].astype(np.float64),np.asarray(mm.tri_verts).astype(np.int64)
def remap(who,p):
    MAP=MAPS[who]; q=dict(p); e0=p['ext']; q['ext']=MAP[e0]
    if not p['name'].startswith('Tam_lot') and (who,e0) in LAB:
        q['name']=p['name'].split('(')[0].strip()+f' ({LAB[(who,e0)]})'
    if p['paint'] is not None:
        pa=np.array([0 if v==0 else MAP[int(v)] for v in p['paint']]); pa[pa==q['ext']]=0
        q['paint']=pa if pa.any() else None
    return q
# ---- Dudu without the garland (same as the 4-colour white version)
dud=[p for p in D['dudu'] if not p['name'].startswith(('Day_den','Bong_den'))]
out=[]; kb=[p for p in dud if p['name'].startswith('Khoa_that_lung')][0]['V']
for p in dud:
    q=dict(p)
    if p['name'].startswith('That_lung'):
        ymid=(kb[:,1].min()+kb[:,1].max())/2
        cut=mf.Manifold.cube((float(np.ptp(kb[:,0])+0.1),float(ymid+60),float(np.ptp(kb[:,2])+0.1))).translate((float(kb[:,0].min()-0.05),-60.0,float(kb[:,2].min()-0.05)))
        m=M(p['V'],p['T'])-cut; q['V'],q['T']=mesh(m); q['paint']=None
    if p['name'].startswith('Tam_lot'):
        cs=[c for c in M(p['V'],p['T']).decompose() if abs(np.mean(np.array(c.bounding_box())[[0,3]]))<25]
        m=cs[0]
        for c in cs[1:]: m=m+c
        q['V'],q['T']=mesh(m)
    out.append(q)
OBJ={o[0]:o for o in D['objects']}
bub=[remap('Bubu',p) for p in OBJ['Bubu'][1]]
# Bubu's belt bulges in front of the buckle's right and top bars (frame looked open like a "C"): trim it behind the buckle mid-plane
kb=[p for p in bub if p['name'].startswith('Khoa_that_lung')][0]['V']
for p in bub:
    if p['name'].startswith('That_lung'):
        ymid=(kb[:,1].min()+kb[:,1].max())/2
        cut=mf.Manifold.cube((float(np.ptp(kb[:,0])+0.1),float(ymid+60),float(np.ptp(kb[:,2])+0.1))).translate((float(kb[:,0].min()-0.05),-60.0,float(kb[:,2].min()-0.05)))
        m0=M(p['V'],p['T']); m=m0-cut; p['V'],p['T']=mesh(m); p['paint']=None
        print('Bubu belt trimmed %.2f mm3'%(m0.volume()-m.volume()))
for p in bub:   # hidden core under the right ear: black (fixes the 1-layer blue dot on the ear tip)
    if p['name'].startswith('Bubu_than_trong_ao z85.80'): p['ext']=3; p['name']='Bubu_than_trong_ao z85.80-86.60 (den, bi che - trung mau tai)'
dud=[remap('Dudu',p) for p in out]
# one plate per file: figure behind, its black base in front, right column free for the prime tower
for who,parts,base in (('Bubu',bub,'De_Bubu'),('Dudu',dud,'De_Dudu')):
    N=dict(D); N['FIL']=FILS[who]
    N['objects']=[(who,parts,1,(95,160),'fig'),(base,OBJ[base][1],1,(95,60),'base')]
    N['PAUSES']={1:[]}; N['PLATE_NAMES']={1:f'{who} + de'}
    N['SCHED']={1:{s:[(0.0,s)] for s in (1,2,3,4)}}
    N['bubu']=bub; N['dudu']=dud
    pickle.dump(N,open(f's5/parts_{who.lower()}.pkl','wb'))
    cols=set()
    for p in parts:
        cols.add(p['ext'])
        if p['paint'] is not None: cols|=set(np.unique(p['paint']).tolist())-{0}
    print(who,'parts',len(parts),'colours',sorted(cols))
    for p in parts: print('   ',p['ext'],p['name'],'' if p['paint'] is None else dict(zip(*[a.tolist() for a in np.unique(p['paint'],return_counts=True)])))
