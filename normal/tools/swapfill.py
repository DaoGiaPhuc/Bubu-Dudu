# replace a fill part in a parts pkl with a new mesh
import pickle,sys
src,fig,prefix,fill,out=sys.argv[1:6]
D=pickle.load(open(src,'rb')); f=pickle.load(open(fill,'rb'))
for p in D[fig]:
    if p['name'].startswith(prefix): p['V'],p['T'],p['paint']=f['V'],f['T'],None; print('replaced',p['name'],len(f['T']))
pickle.dump(D,open(out,'wb'))
