import numpy as np, pickle, sys
sys.path.insert(0,'render'); sys.path.insert(0,'tools'); from export import export
C=pickle.load(open('clean.pkl','rb')); o,m=pickle.load(open('v2.pkl','rb')); oc=pickle.load(open('ocomps.pkl','rb'))
G=pickle.load(open('garments2.pkl','rb')); cls=pickle.load(open('cls.pkl','rb'))
B={v['name']:v for v in o.values()}
COL={'W':'#F7F7F5','BL':'#1279BC','K':'#141414','Y':'#F2C12E','PK':'#F4B1A7','BR':'#C37E5A','GR':'#2F7D45','OR':'#E9A450','DB':'#6B4226'}
def sub(name,cs):
    v=B[name]; mask=np.isin(oc[name],cs); T=v['T'][mask]; u=np.unique(T); r=np.full(len(v['V']),-1); r[u]=np.arange(len(u)); return v['V'][u].astype(np.float64),r[T]
def parts(name):
    P=pickle.load(open('gparams.pkl','rb'))[name]
    out=[]; gar,PP=G[name]
    for nm,ext,mesh in gar:
        if mesh is not None: out.append((nm,ext,mesh[0],mesh[1],None))
    if name=='bubu':
        bV,bT=sub('Bubu_gold',[0]); bV=bV.copy(); bV[:,1]+=PP['belt_front_y']+0.45-bV[:,1].max()
        out.insert(0,('Khoa_that_lung (vang)','Y',bV,bT,None))
        out.append(('Moc_khoa (den)','K',*sub('Bubu_black',[1]),None))
        out.append(('Chom_bong_mu (trang)','W',*sub('Bubu_white',[8]),None))
        c=cls['bubu']; paint=np.full(len(c),'',object)
        paint[c=='black']='K'; paint[np.isin(c,['pink','tongue'])]='PK'
        out.append(('Bubu_than','W',C['bubu']['V'],C['bubu']['T'],paint))
    else:
        bV,bT=sub('Dudu_gold',[0]); bV=bV.copy(); bV[:,1]+=PP['belt_front_y']+0.45-bV[:,1].max()
        out.insert(0,('Khoa_that_lung (den)','K',bV,bT,None))
        out.append(('Moc_khoa (den)','K',*sub('Dudu_black',[1]),None))
        out.append(('Gac (nau dam)','DB',*sub('Dudu_dark_brown',list(range(12))),None))
        from garland import deform
        Vb=C['dudu']['V']; rb_=np.hypot(Vb[:,0]-P['cx'],Vb[:,1]-P['cy']); base_top=float(Vb[(rb_>15)&(Vb[:,2]<6),2].max()); print('base_top',base_top)
        cloth=[(V,T) for nm,ext,V,T,p in out]+[(C['dudu']['V'],C['dudu']['T'])]
        bl=[('GR',sub('Dudu_green',[c])) for c in [1,2,3]]+[('Y',sub('Dudu_gold',[c])) for c in [1,2,3]]+[('RD',sub('Dudu_red',[c])) for c in [0,1,2]]+[('BL',sub('Dudu_blue',[c])) for c in [10,11]]
        w,bb,dy=deform(sub('Dudu_green',[0]),[b for _,b in bl],cloth,P['cx'],base_top); print('garland max move',dy.max().round(2))
        out.append(('Day_den (xanh la)','GR',*w,None))
        for (k,_),(bV,bT) in zip(bl,bb): out.append(('Bong_den_'+k,k,bV,bT,None))
        c=cls['dudu']; paint=np.full(len(c),'',object)
        paint[c=='black']='K'; paint[c=='dark_brown']='DB'; paint[c=='orange']='OR'
        out.append(('Dudu_than','BR',C['dudu']['V'],C['dudu']['T'],paint))
    return out
if __name__=='__main__':
    COL['RD']='#E0404E'
    allp={}
    for name in ['bubu','dudu']:
        ps=parts(name); allp[name]=ps; g=[]
        for nm,ext,V,T,paint in ps:
            if paint is None: g.append((nm,COL[ext],V.astype(np.float32),T))
            else:
                base=paint==''; g.append((nm,COL[ext],V.astype(np.float32),T[base]))
                for k in set(paint[~base]): g.append((nm+k,COL[k],V.astype(np.float32),T[paint==k]))
        export(g,f'render/n2_{name}')
    pickle.dump(allp,open('assembled2.pkl','wb'))
