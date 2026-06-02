import numpy as np
from constants import *
from utils import *

with open(file_path, "rb") as f:
    f.seek(DATA_OFFSET)
    raw = np.frombuffer(f.read(), dtype="<i2")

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

def isStable(n):
    if n == 1:
        return True

    dy = minPaddingidx(nthFrameImg(n,raw)) - minPaddingidx(nthFrameImg(n-1,raw))

    if dy < -1000:
        return True
    else: return False

def get_stableList():
    stableList = []
    for i in range(1,FRAME-1):
        if isStable(i):
            stableList.append(i)
    return stableList

def get_tunnedStableList(stableList):
    i = 0
    while i < len(stableList) -1:
        if stableList[i+1] - stableList[i] < 50:
            del stableList[i]
        else: i += 1
    return stableList

stableList = get_stableList()
print(stableList)
print(
    get_tunnedStableList(stableList)
)