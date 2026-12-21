# Would both figures fit on ONE plate with 1 AMS (4 slots)? Colours needed per layer when printed together,
# filament changes together vs separately, and the infill volume available for "flush into infill".
import pickle,numpy as np
from shapely.ops import unary_union
R=pickle.load(open('audit_slices.pkl','rb')); FN=['Trang','Xanh','Den','Vang','Hong','NauSang','XanhLa','Cam','NauDam']
def cols(n):
    hs=R[n]['hs']; P=R[n]['parts']; d={}
    for k in range(len(hs)):
        u=set()
        for _,_,L in P: u|=set(L[k][1])
        d[round(hs[k],2)]=u
    return d
B,Du,Ba=cols('bubu'),cols('dudu'),cols('base')
zs=sorted(set(B)|set(Du)); bad=[]; prev=set(); ch_sep=0; ch_co=0
for name,d in (('bubu',B),('dudu',Du)):
    pv=set()
    for z in sorted(d):
        c=d[z]; ch_sep+=max(len(c)-1,0)+(1 if pv and c and c!=pv else 0); pv=c or pv
for z in zs:
    c=B.get(z,set())|Du.get(z,set())|Ba.get(z,set())
    ch_co+=max(len(c)-1,0)+(1 if prev and c and c!=prev else 0); prev=c or prev
    if len(c)>4: bad.append((z,len(c),sorted(FN[i-1] for i in c)))
print('layers needing >4 colours at once if printed together:',len(bad),'of',len(zs))
runs=[];
for z,n,c in bad:
    if runs and abs(z-runs[-1][1]-0.16)<1e-3: runs[-1][1]=z; runs[-1][2]=max(runs[-1][2],n)
    else: runs.append([z,z,n,c])
for r in runs[:12]: print('   z %.2f-%.2f: up to %d colours, e.g. %s'%(r[0],r[1],r[2],r[3]))
print('filament changes: separate plates ~%d, together ~%d (%.0f%% fewer)'%(ch_sep,ch_co,100*(1-ch_co/ch_sep)))
# better change count: a layer with n colours costs n-1 changes when it can start with the colour the
# previous layer ended on (Bambu orders the colours that way), n otherwise
def changes(seq):
    tot=0; prev=set()
    for c in seq:
        if not c: continue
        tot+=len(c)-1+(0 if (not prev or prev&c) else 1); prev=c
    return tot
sep={'bubu+base':changes([B.get(z,set())|Ba.get(z,set()) for z in zs]),'dudu':changes([Du[z] for z in sorted(Du)])}
co=changes([B.get(z,set())|Du.get(z,set())|Ba.get(z,set()) for z in zs])
print('BETTER COUNT: separate',sep,'sum',sum(sep.values()),' together',co,' (%.0f%% fewer if it were possible)'%(100*(1-co/sum(sep.values()))))
