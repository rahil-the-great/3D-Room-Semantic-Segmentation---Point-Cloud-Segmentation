import open3d as o3d
import pandas as pd
import numpy as np


pcd = o3d.io.read_point_cloud(r'lounge2.ply')

pcd_stat, _ = pcd.remove_statistical_outlier(nb_neighbors=20, std_ratio=2.0)
pcd_down = pcd_stat.voxel_down_sample(voxel_size=0.03)

rest = pcd_down
final_segments = []

def get_plane(pcd_target, dist_threshold=0.04):
    model, inliers = pcd_target.segment_plane(distance_threshold=dist_threshold,
                                             ransac_n=3,
                                             num_iterations=1000)
    return model, inliers


_, inliers = get_plane(rest)
floor = rest.select_by_index(inliers)
floor.paint_uniform_color([0, 0.8, 0]) 
final_segments.append(floor)
rest = rest.select_by_index(inliers, invert=True)


_, inliers = get_plane(rest)
ceiling = rest.select_by_index(inliers)
ceiling.paint_uniform_color([1, 0, 0])
final_segments.append(ceiling)
rest = rest.select_by_index(inliers, invert=True)


wall_list = []
for i in range(10):
    if len(rest.points) < 1000: break
    
    model, inliers = get_plane(rest, dist_threshold=0.03)

    if len(inliers) < 1500: 
        break 
        
    wall_part = rest.select_by_index(inliers)
    wall_part.paint_uniform_color([0, 0, 1])
    wall_list.append(wall_part)
    rest = rest.select_by_index(inliers, invert=True)

final_segments.extend(wall_list)


labels = np.array(rest.cluster_dbscan(eps=0.12, min_points=20))
max_label = labels.max()
print(f"Furniture clusters found: {max_label + 1}")

clutter_colors = np.random.rand(max_label + 1, 3)
point_colors = np.zeros((len(rest.points), 3))

for i in range(max_label + 1):
    point_colors[labels == i] = clutter_colors[i]


point_colors[labels == -1] = [0.2, 0.2, 0.2] 
rest.colors = o3d.utility.Vector3dVector(point_colors)
final_segments.append(rest)


print("Visualization Legend: Green=Floor, Red=Ceiling, Blue=Walls, Random=Furniture")
o3d.visualization.draw_geometries(final_segments, 
                                  window_name="Complete Semantic Segmentation",
                                  width=1200, height=800,
                                  left=50, top=50)
