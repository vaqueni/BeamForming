import numpy as np
from scipy.signal import hilbert
from constants import *


# ---------------------- data ---------------------- #
file_path  = r"./data/PhantomData/uri_SpV1556_VpF192_FpA343_20071121103247.rfd"
file_paths = r"./data/PhantomData/uri_SpV1556_VpF192_FpA343_*.rfd"


with open(file_path, "rb") as f:
    f.seek(DATA_OFFSET)
    raw = np.frombuffer(f.read(), dtype="<i2")


# ---------------------- functions ---------------------- #
def nthFrame(n,raw):
    frametrim = raw[(n-1)* (samples_per_vector * VECTORS): n* (samples_per_vector * VECTORS)]
    frame = frametrim.reshape((samples_per_vector, VECTORS), order='F')
    frame = frame[VECTOR_HEADER:, :]
    return frame


def frameToBmode(frame):
    analytic = hilbert(frame,axis=0)
    envelope = np.abs(analytic)
    bmode = np.log10(envelope + 1e-3)
    return bmode

def nthFrameImg(n,raw):
    return frameToBmode(nthFrame(n,raw))

# 전체 프레임을 세로로 이어 붙이기
def cascade_all_frames(raw):
    frames = []
    for i in range(1,FRAME+1):
        frames.append(nthFrame(i,raw))
    cascaded_Frame = np.vstack(frames)
    return cascaded_Frame