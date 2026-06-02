# 해당 코드는 'paddinglist.txt'를 출력합니다.
# padding의 y축 최솟값(제일 윗부분)들이 txt 파일에 저장됩니다.
import numpy as np
from constants import *
from utils import *


with open(file_path, "rb") as f:
    f.seek(DATA_OFFSET)
    raw = np.frombuffer(f.read(), dtype="<i2")   # Little endian int16

def hasPadding(li):
    padding_boundary = []
    xlen = len(li)
    ylen = len(li[0])
    ystart = int(ylen * 0.25)
    yend   = int(ylen * 0.75)
    li = li[:,ystart: yend]
    for idx in range(xlen):
        std_of_x = np.std(li[idx])
        if std_of_x < 0.01:
            return False
    if len(padding_boundary) == 0:
        return True
    
def paddingendlist(li):
    padding_boundary = []
    xlen = len(li)
    ylen = len(li[0])
    ystart = int(ylen * 0.25)
    yend   = int(ylen * 0.75)
    li = li[:,ystart: yend]
    for idx in range(xlen):
        std_of_x = np.std(li[idx])
        if std_of_x < 0.01:
            padding_boundary.append(idx)
    if len(padding_boundary) == 0:
        return ['empty list']
    minP = min(padding_boundary)
    maxP = max(padding_boundary)
    output = [minP,maxP]
    if maxP - minP <= 1000:
        return [minP]
    return padding_boundary

def whole_padding_end_list():
    padding_list = []
    for i in range(1,FRAME):
        nthpadding = paddingendlist(
            frameToBmode(
                nthFrame(i)
                )
            )
        for p in nthpadding:
            if type(p) != int:
                print(f"index {i} has no padding")
                continue
            padding_list.append(
                p + (i-1) * SAMPLES
            )
    
    return padding_list



def frameToBmode(frame):
    analytic = hilbert(frame,axis=0)
    envelope = np.abs(analytic)
    bmode = np.log10(envelope + 1e-3)
    return bmode
bmode1 = frameToBmode(
    nthFrame(1)
)


padding_list = whole_padding_end_list()

def cleanPadding(li):
    i = 0
    while i < len(li) - 1:
        if li[i+1] - li[i] < 1000:
            del li[i]
        else:
            i += 1
    return li
padding_list = whole_padding_end_list()
padding_list = cleanPadding(padding_list)


with open("paddinglist.txt", "w") as f:
    for item in padding_list:
        f.write(str(item) + "\n")