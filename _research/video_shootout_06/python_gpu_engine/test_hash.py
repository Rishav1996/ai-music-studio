import numpy as np
from numba import njit

@njit
def test_hash():
    out = np.zeros((1000000, 3), dtype=np.float32)
    for i in range(1000000):
        n = (i ^ 61) ^ (i >> 16)
        n = (n + (n << 3)) & 0xFFFFFFFF
        n = n ^ (n >> 4)
        n = (n * 0x27d4eb2d) & 0xFFFFFFFF
        n = n ^ (n >> 15)
        sd1 = (n & 0x00FFFFFF) / 16777216.0
        n2 = (n * 1664525 + 1013904223) & 0xFFFFFFFF
        sd2 = (n2 & 0x00FFFFFF) / 16777216.0
        n3 = (n2 * 1664525 + 1013904223) & 0xFFFFFFFF
        sd3 = (n3 & 0x00FFFFFF) / 16777216.0
        out[i, 0] = sd1
        out[i, 1] = sd2
        out[i, 2] = sd3
    return out

res = test_hash()
print('Unique x in 1M:', len(np.unique(res[:, 0])))
print('Mean x:', np.mean(res[:, 0]), 'Std:', np.std(res[:, 0]))

