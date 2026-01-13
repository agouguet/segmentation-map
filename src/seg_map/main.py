#!/usr/bin/env python3
import os
import random
import sys
import time

import matplotlib
from matplotlib import pyplot as plt

from seg_map.polygonal_map.polygonal_map import Map, PolygonalMap

# small / hospital / discord
scenario = "./src/seg_map/data/discord"
map = Map(scenario)

matplotlib.use('Qt5Agg')
fig, (ax1, ax2, ax3, ax4) = plt.subplots(1, 4)

ax1.imshow(map.color)
ax1.set_title("RGB Map (initial map)")

ax2.imshow(map.gray, cmap='gray', vmin=0, vmax=1)
ax2.set_title("Gray Map")

ax3.imshow(map.segmented)
ax3.set_title("Segmented Map (each region with a index)")

ax4.imshow(map.highlight_segmented())
ax4.set_title("Segmented Map with random color")

figManager = plt.get_current_fig_manager()
ax1.axis('off')
ax1.set_aspect('equal', adjustable='box')
ax2 .axis('off')
ax2.set_aspect('equal', adjustable='box')
plt.show()


