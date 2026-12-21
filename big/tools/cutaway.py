# Vertical cut through a figure, before vs after recolouring the body hidden under the clothes.
import pickle,sys,numpy as np,trimesh,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
COL=['#F7F7F5','#1E88E5','#141414','#F2C230','#F4A7B9','#D9A177','#2E8B3E','#E9A450','#6B4226']
def draw(ax,parts,title):
    for p in sorted(parts,key=lambda p:0 if '_than' in p['name'] else 1):
        m=trimesh.Trimesh(p['V'],p['T'],process=False); cx=0.5*(m.bounds[0][0]+m.bounds[1][0])
        s=m.section(plane_origin=CEN,plane_normal=[1,0,0])
        if s is None: continue
        for e in s.entities:
            pts=s.vertices[e.points][:,1:]
            ax.add_patch(Polygon(pts,closed=True,fc=COL[p['ext']-1],ec='#333' if '_than' not in p['name'] else '#999',lw=0.3 if '_than' not in p['name'] else 0.1,alpha=0.92 if '_than' not in p['name'] else 1))
    ax.set_aspect('equal'); ax.autoscale(); ax.set_title(title,fontsize=11); ax.axis('off')
fig_name=sys.argv[3]
A=pickle.load(open(sys.argv[1],'rb'))[fig_name]; B=pickle.load(open(sys.argv[2],'rb'))[fig_name]
body=[p for p in A if p['name'].endswith('_than')][0]; CEN=body['V'].mean(0)
fig,ax=plt.subplots(1,2,figsize=(10,7),dpi=130)
draw(ax[0],A,'Trước: lõi thân màu da/trắng chạy suốt bên trong áo'); draw(ax[1],B,'Sau (v5.7): lõi bị áo/mũ che → in bằng màu đang in ở lớp đó')
plt.suptitle(f'{fig_name.capitalize()} – mặt cắt dọc giữa (màu lõi bên trong, nhìn từ ngoài không thấy)',fontsize=12); plt.tight_layout(); plt.savefig(sys.argv[4])
