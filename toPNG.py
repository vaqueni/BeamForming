import numpy as np
from utils import *
import matplotlib.pyplot as plt
'''
for i in range(1,FRAME):
    img = nthFrameImg(i,raw)

    plt.figure(figsize=(6,6))
    plt.imshow(img, cmap="gray", aspect=img.shape[1] / img.shape[0])
    plt.title(f'Frame{i:03d}')
    plt.xlabel('Vector (channel)')
    plt.ylabel('Depth (sampels)')
    plt.savefig(f"./frames/as MATLAB/20071121102928_1/frame_00{i:03d}.png", dpi=300, bbox_inches='tight')
    print(f"{i:03d} done")
    plt.tight_layout()
    plt.close() 
    print(f'{i}/{FRAME} done')
    '''


img = nthFrameImg(1,raw)

plt.figure(figsize=(6,6))
plt.imsave(
    "frames/frame_analysis/test.png",
    img,
    cmap="gray"
)
plt.tight_layout()
plt.close() 

