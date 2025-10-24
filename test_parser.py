import open3d
import anvil
from random import choice



empty_region = anvil.EmptyRegion(0, 0)


stone = anvil.Block('minecraft', 'stone')
dirt = anvil.Block('minecraft', 'dirt')

# Make a 16x16x16 cube of either stone or dirt blocks
for y in range(16):
    for z in range(16):
        for x in range(16):
            empty_region.set_block(stone, x, y, z)

empty_region.save('files/1.15.1/r.0.0.mca')

region = anvil.Region.from_file('files/1.15.1/r.0.0.mca')

chunk = anvil.Chunk.from_region(region, 0, 0)
block = chunk.get_block(10, 10, 10)
print(block.id)