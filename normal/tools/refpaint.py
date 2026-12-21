import re, numpy as np, sys, pickle, zipfile, collections
def decode(s):
    # returns dict state->weight (fraction of triangle area, approx: equal split of children)
    codes=[int(c,16) for c in reversed(s)]
    pos=[0]; out=collections.Counter()
    def node(w):
        c=codes[pos[0]]; pos[0]+=1
        ns=c&3
        if ns==0:
            st=c>>2
            if st==3: st=codes[pos[0]]+3; pos[0]+=1
            out[st]+=w
        else:
            n=ns+1
            for i in range(n): node(w/n)
    node(1.0)
    return out
def load(path, member):
    data=zipfile.ZipFile(path).read(member)
    vi=data.index(b'<triangles')
    V=np.array(re.findall(rb'x="([^"]+)" y="([^"]+)" z="([^"]+)"',data[:vi]),dtype=np.float64)
    tris=re.findall(rb'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"(?: (?:slic3rpe:mmu_segmentation|paint_color)="([0-9A-Fa-f]*)")?',data[vi:])
    T=np.array([t[:3] for t in tris],dtype=np.int64)
    S=[t[3].decode() for t in tris]
    return V,T,S
if __name__=='__main__':
    V,T,S=load(sys.argv[1],sys.argv[2])
    print(V.shape,T.shape,V.min(0),V.max(0))
    states=np.zeros(len(T),np.int16); tot=collections.Counter(); mixed=0
    for i,s in enumerate(S):
        if s:
            d=decode(s); st=max(d,key=d.get); states[i]=st
            if len(d)>1: mixed+=1
            for k,v in d.items(): tot[k]+=v
    print('states',tot,'mixed',mixed, np.bincount(states))
    np.save(sys.argv[3],dict(V=V,T=T,states=states),allow_pickle=True)
