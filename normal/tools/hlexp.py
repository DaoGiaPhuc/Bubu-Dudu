# export one figure from a parts pkl with chosen parts highlighted (red) for close-up QC
import pickle,sys,os,numpy as np; sys.path.insert(0,'render'); from export import export
pk,fig,out,hl=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4].split(',')
D=pickle.load(open(pk,'rb')); FIL=D['FIL']; G=[]
for i,p in enumerate(D[fig]):
    col='#E02020' if any(p['name'].startswith(h) for h in hl) else FIL[p['ext']-1][1]
    G.append((f"f{p['ext']}_{i}",col,p['V'].astype(np.float32),p['T']))
export(G,out)
