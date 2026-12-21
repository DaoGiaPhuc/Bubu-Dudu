# addfill.py PARTS_IN PARTS_OUT obj name ext fill.pkl [obj name ext fill.pkl ...]
import pickle, sys, numpy as np
D=pickle.load(open(sys.argv[1],'rb')); a=sys.argv[3:]
for i in range(0,len(a),4):
    obj,name,ext,fp=a[i:i+4]; V,T=pickle.load(open(fp,'rb'))
    lst=[p for p in D[obj] if p['name']!=name]
    lst.insert(len(lst)-1,dict(name=name,V=V,T=T,ext=int(ext),paint=None))
    D[obj][:]=lst
pickle.dump(D,open(sys.argv[2],'wb'))
