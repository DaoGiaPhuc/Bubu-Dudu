# Split every triangle that crosses the plane z = z0 (watertight: shared edges get the same new vertex),
# so paint can follow an exact horizontal line. Returns V, T, paint (sub-faces inherit their parent's paint).
import numpy as np
def split_z(V, T, paint, z0, eps=1e-5):
    V = V.copy(); V[np.abs(V[:, 2] - z0) < eps, 2] = z0 - eps          # nothing exactly on the plane
    above = V[:, 2] > z0; s = above[T].sum(1); cross = (s == 1) | (s == 2)
    newV = []; cache = {}
    def cut(a, b):
        k = (a, b) if a < b else (b, a)
        if k not in cache:
            pa, pb = V[a], V[b]; t = (z0 - pa[2]) / (pb[2] - pa[2])
            cache[k] = len(V) + len(newV); newV.append(pa + t * (pb - pa))
        return cache[k]
    outT = [T[~cross]]; outP = [paint[~cross]]; nt = []; npnt = []
    for i in np.where(cross)[0]:
        a, b, c = T[i]; ab = above[[a, b, c]]
        # rotate so that the lone vertex (the one on its own side) is first, keeping orientation
        lone = np.where(ab != (ab.sum() >= 2))[0][0] if ab.sum() == 1 or ab.sum() == 2 else 0
        tri = np.roll(np.array([a, b, c]), -lone); p, q, r = tri
        m1 = cut(p, q); m2 = cut(p, r)
        nt += [[p, m1, m2], [m1, q, r], [m1, r, m2]]; npnt += [paint[i]] * 3
    V2 = np.vstack([V, np.array(newV)]) if newV else V
    T2 = np.vstack(outT + [np.array(nt, np.int64)]) if nt else T
    P2 = np.concatenate(outP + [np.array(npnt, paint.dtype)]) if nt else paint
    return V2, T2, P2
