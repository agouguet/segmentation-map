# Segmentation Map

Package to segmented room in a map (.yaml)

## How to install

```
git clone https://github.com/agouguet/segmentation-map.git
```
```
cd segmentation-map
```
```
pip install .
```

## Test

```
cd segmentation-map
```
```
python3 src/seg_map/main.py
```

### In your script

```
#!/usr/bin/env python3
import matplotlib
from matplotlib import pyplot as plt
from seg_map.polygonal_map.polygonal_map import Map

path = <path to your map>
map = Map(path)

...
```