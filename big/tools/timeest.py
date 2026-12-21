# Rough print-time / filament estimate per plate from the layer slices (audit2 -> audit_slices.pkl).
# Model (Bambu P2S, 0.16 mm High Quality, PLA, 0.42 mm lines): every colour region gets 3 walls,
# the rest is 15 % sparse infill with ~30 % of it printed solid (many top/bottom skins on round figures),
# effective speeds include acceleration on short curved paths. Filament changes dominate.
import pickle,numpy as np
from shapely.ops import unary_union
R=pickle.load(open('audit_slices.pkl','rb'))
LW,LH,RHO=0.42,0.16,1.24e-3            # mm, mm, g/mm3
V_OUT,V_IN,V_SP,V_SOL=90.,140.,220.,150.   # effective mm/s
SOLID=0.30; MIN_LT=4.0; TRAVEL=1.18; SUPPORT=1.10
CHG=(45.,70.); FLUSH=(150.,350.)         # s per change, mm3 purged per change
_D=pickle.load(open(__import__('os').environ.get('PARTS','parts3.pkl'),'rb'))
PAUSES={'bubu':[z for z,_,_ in _D['PAUSES'][1]],'dudu':[z for z,_,_ in _D['PAUSES'][2]]}; del _D
def layer_model(names):
    out=None
    for n in names:
        hs=np.array(R[n]['hs']); P=R[n]['parts']
        rows=[]
        for k in range(len(hs)):
            gs=[L[k][0] for _,_,L in P if L[k][0] is not None and not L[k][0].is_empty]
            A=unary_union(gs).area if gs else 0.0
            use={}
            for _,_,L in P:
                for c,l in L[k][1].items(): use[c]=use.get(c,0)+l
            Pk=sum(use.values()); wall_len=min(3*Pk, A/LW); wall_area=wall_len*LW
            inner=max(A-wall_area,0); sp_len=inner*(1-SOLID)*0.15/LW; so_len=inner*SOLID/LW
            t=(Pk/V_OUT+max(wall_len-Pk,0)/V_IN+sp_len/V_SP+so_len/V_SOL)*TRAVEL
            vol=(wall_len+sp_len+so_len)*LW*LH
            f=2 if n=='base' else 1      # plate 1 carries two (near-identical) bases; slices hold one
            rows.append((round(hs[k],2),t*f,vol*f,set(use)))
        out=rows if out is None else out
        if out is not rows:   # merge by layer height (bases share plate 1 with Bubu)
            d={r[0]:list(r) for r in out}
            for z,t,v,c in rows:
                if z in d: d[z][1]+=t; d[z][2]+=v; d[z][3]=d[z][3]|c
                else: d[z]=[z,t,v,c]
            out=[tuple(d[z]) for z in sorted(d)]
    return out
for plate,names,fig in ((1,['bubu','base'],'bubu'),(2,['dudu'],'dudu')):
    rows=layer_model(names); tm=0; vol=0; nchg=0; prev=set(); cum=[]
    for z,t,v,c in rows:
        # n colours cost n-1 changes when the layer can start with a colour of the previous layer
        # (Bambu orders a layer's colours that way), one more otherwise
        ch=(len(c)-1+(0 if (not prev or prev&c) else 1)) if c else 0; nchg+=ch; prev=c or prev
        tm+=max(t,MIN_LT)*SUPPORT; vol+=v; cum.append((z,tm,nchg))
    w=vol*RHO
    lo=tm+nchg*CHG[0]; hi=tm+nchg*CHG[1]
    print(f'Plate {plate} ({"+".join(names)}): {len(rows)} layers, model {w:.0f} g, motion ~{tm/3600:.1f} h, filament changes ~{nchg}')
    print(f'   change time {nchg*CHG[0]/3600:.1f}-{nchg*CHG[1]/3600:.1f} h  -> TOTAL ~{lo/3600:.1f}-{hi/3600:.1f} h; purge waste ~{nchg*FLUSH[0]*RHO:.0f}-{nchg*FLUSH[1]*RHO:.0f} g')
    for zp in PAUSES[fig]:
        z,tt,nc=[r for r in cum if r[0]>=zp-1e-6][0]
        print(f'   pause Z {zp:5.2f}: after ~{(tt+nc*CHG[0])/3600:.1f}-{(tt+nc*CHG[1])/3600:.1f} h')
# rough grams per colour (model only): layer volume shared by each colour's outline length
FN=['Trang','Xanh','Den','Vang','Hong','NauSang','XanhLa','Cam','NauDam']
for names in (['bubu','base'],['dudu']):
    g={}
    for n in names:
        hs=R[n]['hs']; P=R[n]['parts']
        for k in range(len(hs)):
            use={}
            for _,_,L in P:
                for c,l in L[k][1].items(): use[c]=use.get(c,0)+l
            gs=[L[k][0] for _,_,L in P if L[k][0] is not None and not L[k][0].is_empty]
            if not use: continue
            A=unary_union(gs).area; tot=sum(use.values())
            v=(min(3*tot,A/LW)*LW + max(A-min(3*tot,A/LW)*LW,0)*(SOLID+(1-SOLID)*0.15))*LH
            for c,l in use.items(): g[FN[c-1]]=g.get(FN[c-1],0)+v*l/tot*RHO*(2 if n=='base' else 1)
    print('+'.join(names),{k:round(v,1) for k,v in sorted(g.items(),key=lambda x:-x[1])})
