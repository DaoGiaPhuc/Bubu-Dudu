import re, numpy as np, sys, pickle
def load(path):
    data=open(path,'rb').read()
    mats=re.findall(rb'<base name="([^"]*)" displaycolor="([^"]*)"',data)
    objs={}
    for m in re.finditer(rb'<object id="(\d+)" name="([^"]*)"[^>]*pindex="(\d+)"',data):
        start=m.end(); end=data.index(b'</object>',start); seg=data[start:end]
        vi=seg.index(b'<triangles')
        V=np.array(re.findall(rb'x="([^"]+)" y="([^"]+)" z="([^"]+)"',seg[:vi]),dtype=np.float32)
        T=np.array(re.findall(rb'v1="(\d+)" v2="(\d+)" v3="(\d+)"',seg[vi:]),dtype=np.int32)
        extra=set(re.findall(rb'<triangle [^>]*?(p\w*="[^"]*")',seg[vi:vi+2000000]))
        objs[m.group(1).decode()]=dict(name=m.group(2).decode(),pindex=int(m.group(3)),V=V,T=T,extra=extra)
        print(m.group(1),m.group(2),m.group(3),V.shape,T.shape,V.min(0),V.max(0),list(extra)[:3],flush=True)
    return objs,mats
if __name__=='__main__':
    o,m=load(sys.argv[1]); print(m)
    pickle.dump((o,m),open(sys.argv[2],'wb'))
