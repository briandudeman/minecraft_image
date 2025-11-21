import open3d as o3d
import matplotlib.pyplot as plt
import numpy as np
import open3d

import amulet
from amulet.api.block import Block



level = amulet.load_level("C:/Users/Stick/AppData/Roaming/.minecraft/saves/test3")

# pick a game version that we want to work with.
# see the next page to see what versions are available.
game_version = ("java", (1, 15, 1))  # the version that we want the block data in.

#print("Read Redwood dataset")
redwood_rgbd = o3d.data.SampleRedwoodRGBDImages()
color_raw = o3d.io.read_image(redwood_rgbd.color_paths[0])
depth_raw = o3d.io.read_image(redwood_rgbd.depth_paths[0])
rgbd_image = o3d.geometry.RGBDImage.create_from_color_and_depth(
    color_raw, depth_raw)
#print(rgbd_image)


pcd = o3d.geometry.PointCloud.create_from_rgbd_image(
    rgbd_image,
    o3d.camera.PinholeCameraIntrinsic(
        o3d.camera.PinholeCameraIntrinsicParameters.PrimeSenseDefault))
# Flip it, otherwise the pointcloud will be upside down
pcd.transform([[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1]])
#o3d.visualization.draw_geometries([pcd])
#np.set_printoptions(threshold=np.inf)
depth_as_array = np.asarray(rgbd_image.depth)
depth_as_array = np.round(10*depth_as_array)
indices = np.nonzero(depth_as_array)
#print(indices)
#print(np.shape(depth_as_array))
block = Block("minecraft", "stone")
for i in range(indices[0].size):
    #print(indices[1][i])
    #print(indices[0][i])
    #print(((depth_as_array[indices[0][i]][indices[1][i]])), "\n")
    try:
        '''level.set_version_block(
            indices[0][i] / 10,  # x location
            indices[1][i] / 10,  # y location
            (int)(depth_as_array[indices[0][i]][indices[1][i]]),  # z location
            "minecraft:overworld",  # dimension
            game_version,
            block,
        )'''
        print("x", indices[0][i] / 10)
        print("y", indices[1][i] / 10)
        print("z", (int)(depth_as_array[indices[0][i]][indices[1][i]]))
        #empty_region.set_block(stone, indices[0][i] / 10, indices[1][i] / 10, (int)(10*depth_as_array[indices[0][i]][indices[1][i]]))

    except:
        pass





# save the changes to the world
level.save()

# close the world
level.close()