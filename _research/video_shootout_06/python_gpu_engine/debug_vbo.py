import numpy as np
import point_cloud_atlas_1m as pca
import render_1m_dot_monochrome_video as r1m

p_a = np.zeros((1000000, 3), dtype=np.float32)
p_b = np.zeros((1000000, 3), dtype=np.float32)
vel = np.zeros((1000000, 3), dtype=np.float32)
vbo = np.zeros((1000000, 3), dtype=np.float32)

pca.sample_biplane_1m(p_a, 1.33, 0.0, 0.0)
r1m.morph_and_project_1m_dots(
    p_a, p_b, vel, vbo, 1.33, 0.016, 0.0, 0.0, 0.0,
    0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
)

print('p_a x:', p_a[:,0].min(), p_a[:,0].max())
print('p_a y:', p_a[:,1].min(), p_a[:,1].max())
print('p_a z:', p_a[:,2].min(), p_a[:,2].max())
print('ndc_x range:', vbo[:,0].min(), vbo[:,0].max())
print('ndc_y range:', vbo[:,1].min(), vbo[:,1].max())
print('psize range:', vbo[:,2].min(), vbo[:,2].max())
in_screen = np.mean((np.abs(vbo[:,0]) <= 1.0) & (np.abs(vbo[:,1]) <= 1.0))
print('Fraction inside [-1, 1]:', in_screen)

