import glob
import numpy as np
from constants import *
from utils import *
from scipy.signal import correlate

raws = []

file_paths = glob.glob(r"./data/PhantomData/uri_SpV1556_VpF192_FpA343_*.rfd")
for fp in file_paths:
    with open(fp,'rb') as f:
        f.seek(DATA_OFFSET)
        raws.append(np.frombuffer(f.read(),dtype='<i2'))


# print(raws)

def minPaddingidx(frame):
    padding_boundary = []
    xlen = len(frame)
    ylen = len(frame[0])
    ystart = int(ylen * 0.25)
    yend   = int(ylen * 0.75)
    frame = frame[:,ystart: yend]
    for idx in range(xlen):
        std_of_x = np.std(frame[idx])
        if std_of_x < 0.01:
            padding_boundary.append(idx)
    if not padding_boundary:
        return -1
    output = min(padding_boundary)
    
    return output

def isStable(n,raw):
    if n == 1:
        return True

    dy = minPaddingidx(nthFrameImg(n,raw)) - minPaddingidx(nthFrameImg(n-1,raw))

    if dy < -1000:
        return True
    else: return False

def get_stableList(raw):
    stableList = []
    for i in range(1,FRAME-1):
        if isStable(i,raw):
            stableList.append(i)
    return stableList

def get_tunnedStableList(stableList):
    i = 0
    while i < len(stableList) -1:
        if stableList[i+1] - stableList[i] < 50:
            del stableList[i]
        else: i += 1
    return stableList

def get_verticalDrift(img):
    ylen = len(img)
    img = img[ylen - 100:][:10]
    idx_flat = np.argmax(img)
    y,x = np.unravel_index(idx_flat, img.shape)

    return [x,y + ylen -100]

import os
import matplotlib.pyplot as plt
for fp, r in zip(file_paths, raws):
    name = os.path.splitext(os.path.basename(fp))[0]

    stableList = get_stableList(r)
    stableList = get_tunnedStableList(stableList)

    for idx,i in enumerate(stableList):
        img = nthFrameImg(i,r)
        plt.figure(figsize=(6,6))
        plt.imshow(img, cmap="gray", aspect=img.shape[1] / img.shape[0])
        plt.title(f'Frame{idx:03d}')
        plt.xlabel('Vector (channel)')
        plt.ylabel('Depth (sampels)')
        output_path = f"./frames/stable/{name}_frame_{idx:03d}.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(get_verticalDrift(img),idx)
        # plt.tight_layout()
        plt.close()
        print('one frame done') 
    print('raw done')