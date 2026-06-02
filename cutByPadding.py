import numpy as np
from utils import *
import matplotlib.pyplot as plt

with open("paddinglist.txt",'r') as f:
    lines = f.readlines()

paddinglist = [int(line.strip()) for line in lines]
paddinglist.insert(0,0)
FRAME = len(paddinglist)

# 전체 프레임을 세로로 이어 붙이기

def cascade_all_frames(raw):
    frames = []
    for i in range(1,FRAME+1):
        frames.append(nthFrame(i,raw))
    cascaded_Frame = np.vstack(frames)
    return cascaded_Frame

whole_frame = cascade_all_frames(raw)

for i in range(0,FRAME-1):
    # print(i,end =' ')
    framestart = paddinglist[i]
    frameend   = paddinglist[i+1]
    slicedframe = whole_frame[framestart:frameend]
    bmode = frameToBmode(slicedframe)


    plt.figure(figsize=(6,6))
    plt.imshow(bmode, cmap="gray", aspect=bmode.shape[1] / bmode.shape[0])
    plt.title(f'Frame{i+1:03d}')
    plt.xlabel('Vector (channel)')
    plt.ylabel('Depth (sampels)')
    # plt.colorbar()
    plt.savefig(f"./frames/20071121102928/frame_00{i+1:03d}.png", dpi=300, bbox_inches='tight')
    plt.tight_layout()
    # plt.show()
    plt.close() 
    print(f'{i}/{FRAME} done')