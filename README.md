# 3D-Room-Semantic-Segmentation---Point-Cloud-Segmentation
• Segmented 3D indoor room scenes from Stanford S3DIS dataset PLY files into structural planes and discrete objects using a classical geometry pipeline.

<img width="671" height="537" alt="lounge2" src="https://github.com/user-attachments/assets/aa60dcfc-e209-407c-b925-a580441ca893" />

<img width="692" height="527" alt="lounge2-2" src="https://github.com/user-attachments/assets/8144fecc-35e7-4d87-aa63-683e09b6391d" />


NOTE-
the lounge2.ply is a very large file and exceeds the file size limit of github
https://drive.google.com/file/d/1ruO-V49Xv887nbsX8W6hL2Ejg3dolzDx/view?usp=drive_link
please use this link to download it and change the file path (in the  beginning of the code)

## Objective  

- Segment 3D room scenes into components using **unsupervised clustering**.  
- Use only geometry-based methods (no training, no neural networks).  
- Explore rules and heuristics to assign semantic labels to clusters.  

1. Dataset & Preprocessing  
- Used `.ply` files from **S3DIS** indoor 3D scene dataset.  
- Applied preprocessing steps:  
  - **Denoising** (e.g., statistical or radius outlier removal).  
  - **Voxel downsampling** to reduce point density.
2. Applied RANSAC iteratively to robustly detect and extract planar surfaces — floor, walls, and ceiling from raw point
cloud data.
3. Used DBSCAN clustering on residual non-planar points to isolate and segment individual objects within the scene.
4. Built a complete PLY ingestion-to-segmentation pipeline handling noisy, large-scale real-world 3D scan data without deep
learning




## Contact Info

-Name: Rahil Vats
-Contact number - 8826259942
-Email address - rahil2vxts@gmail.com
