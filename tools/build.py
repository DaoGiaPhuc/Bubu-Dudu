# Build per-triangle material assignment for body meshes
import numpy as np, pickle
o,m=pickle.load(open('v2.pkl','rb'))
comps=pickle.load(open('comps.pkl','rb'))
FOOT_Z=5.0
def classify(name, key):
    lab,info=comps[name]; st=np.load(f'{name}_ref.npy',allow_pickle=True).item()['states']
    V=o[key]['V'];T=o[key]['T']; zc=V[T][:,:,2].mean(1)
    out=np.empty(len(T),object)
    if name=='bubu':
        out[:]='white'
        for i,d in enumerate(info):
            sel=lab==i; s=d['state']
            if s==2: out[sel]='tongue' if d['mx'][0]-d['mn'][0]<4 else 'pink'
            elif s==3:
                if d['mx'][2]<=2.2: out[sel]='black'            # stand base
                elif d['mn'][2]>=35: out[sel]='black'           # ears, eyes, mouth outline
                else: out[sel]='HID_black'                      # neck ring, bag face
            elif s in(4,5): out[sel]='HID_bag'
        feet=(st==0)&(lab!=83)&(zc<FOOT_Z)&(zc>2.0)
        out[feet]='black'
        base_bottom=np.array([info[l]['mx'][2]<=0.01 for l in lab]) if False else None
    else:
        out[:]='dudu_body'
        for i,d in enumerate(info):
            sel=lab==i; s=d['state']
            if s==3:
                if d['mx'][2]<=2.2: out[sel]='black'
                elif d['mn'][2]>=50: out[sel]='dark_brown'      # inner ears
                elif d['mn'][2]>=30: out[sel]='black'           # eyes, mouth
                else: out[sel]='HID_doll'
            elif s==4: out[sel]='orange' if d['mn'][2]>=28 else 'HID_strap'
            elif s in(1,2): out[sel]='HID_doll'
            elif s==5 and d['n']<1000: out[sel]='HID_doll'
    return out
if __name__=='__main__':
    import collections
    r={n:classify(n,k) for n,k in [('bubu','2'),('dudu','7')]}
    for n,v in r.items(): print(n,collections.Counter(v))
    pickle.dump(r,open('cls.pkl','wb'))
