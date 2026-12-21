# Lay Dudu's light garland onto the fitted suit: each wire cross-section is moved rigidly
# toward the nearest cloth point until the tube is slightly embedded (fused for printing).
import numpy as np, open3d as o3d
from scipy.spatial import cKDTree
def scene_of(meshes):
    s=o3d.t.geometry.RaycastingScene()
    for V,T in meshes: s.add_triangles(o3d.core.Tensor(V.astype(np.float32)),o3d.core.Tensor(T.astype(np.uint32)))
    return s
def smoothstep(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def deform(wire,bulbs,cloth,cx,base_top,rw=0.715,embed=0.12,iters=3):
    V,T=wire; sc=scene_of(cloth); kd=cKDTree(V)
    nb=kd.query_ball_point(V,1.0); c=np.array([V[i].mean(0) for i in nb])     # tube centreline estimate
    ax=np.abs(c[:,0]-cx)
    w=np.maximum(1-smoothstep(15.5,18.0,ax), smoothstep(12.0,15.0,c[:,2]))  # loop over body vs. free hanging ends
    U=np.zeros_like(V)
    for _ in range(iters):
        q=(c+U).astype(np.float32); r=sc.compute_closest_points(o3d.core.Tensor(q))['points'].numpy()
        v=r-q; dist=np.linalg.norm(v,axis=1); ok=(dist<14)
        step=np.where(ok[:,None], v*(1-(rw-embed)/np.maximum(dist,1e-6))[:,None],0)*w[:,None]
        U=U+step
        nb2=kd.query_ball_point(V,2.2)
        for _ in range(6): U=np.array([U[i].mean(0) for i in nb2])
    # free ends: drop onto the base disc so they print supported
    low=V[:,2]+U[:,2]; drop=np.clip(low.min()-(base_top-0.25),0,None)
    endw=(1-w)*smoothstep(7.0,3.0,V[:,2])
    # ends hang outside the base disc (r~16 mm) -> left free, tree supports carry them
    out_b=[]
    for bV,bT in bulbs:
        j=kd.query(bV.mean(0))[1]; out_b.append((bV+U[j],bT))
    return (V+U,T),out_b,np.linalg.norm(U,axis=1)
