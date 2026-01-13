import os
from os.path import dirname
import matplotlib
from matplotlib import pyplot as plt, image
import numpy as np
import yaml
import cv2
from importlib_resources import files

from .py_floor_plan_segmenter.modules import do_segment
from .py_floor_plan_segmenter.debugging.visualization import convert_uint8_to_rgb_random_rgb, highlight, labels_2_colored_with_background

script_dir = files('seg_map.polygonal_map').joinpath("py_floor_plan_segmenter/custom.yml")
with open(script_dir) as f:
    config = yaml.load(f, Loader=yaml.SafeLoader)
    sigma_start = config["compute_labels_list"]["sigma_start"]
    sigma_step = config["compute_labels_list"]["sigma_step"]

def open_image(path):
    try:
        if os.path.exists(path):
            return cv2.imread(path)
    except cv2.error as e:
            print(f'Could not open file: {e}')

def rgb_to_labels(rgb):
    h, w, _ = rgb.shape
    labels = np.zeros((h, w), dtype=np.int32)

    colors, inverse = np.unique(
        rgb.reshape(-1, 3),
        axis=0,
        return_inverse=True
    )

    labels[:] = inverse.reshape(h, w)
    return labels

class Map():
    def __init__(self, map_directory_path) -> None:
        self.path = map_directory_path
        self.config = self.open_config()
        self._color = None
        self._gray = None
        self._segmented = None

    def open_config(self):
        try:
            map_config = open(self.path + "/map.yaml")
            return yaml.safe_load(map_config)
        except OSError as e:
            print(f'Could not open file: {e}')
        
    @property
    def color(self):
        if self._color is not None:
            return self._color
        
        self._color = open_image(self.path + "/" + self.config["image"])
        return self._color

    @property
    def gray(self):
        if self._gray is not None:
            return self._gray
        
        self._gray = cv2.cvtColor(self.color.copy(), cv2.COLOR_BGR2GRAY)
        self._gray = np.float32(np.invert(self._gray).astype(float) / 255)
        return self._gray
    
    @property
    def segmented(self, save=True):
        if self._segmented is not None:
            return self._segmented

        path = self.path + "/segmented.png"

        if os.path.exists(path):
            img = cv2.imread(path)
            if img.ndim == 3:
                self._segmented = rgb_to_labels(img)
            else:
                self._segmented = img
            return self._segmented
        
        self._segmented = do_segment(self.gray, **config)
        if save:
            cv2.imwrite(path, self._segmented)
        return self._segmented

        
    def highlight_segmented(self):
        labels = self.segmented                # (H,W) int
        segments_color = convert_uint8_to_rgb_random_rgb(
            labels,
            exclude=[0, np.max(labels)]
        )
        return highlight(self.gray, segments_color, (1., 1., 1.), 1.0)