import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, lfilter
from utils import *
from constants import *

# ---------------------- data ---------------------- #
file_path = r"./data/PhantomData/uri_SpV1556_VpF192_FpA343_20071121103247.rfd"

with open(file_path, "rb") as f:
    f.seek(DATA_OFFSET)
    raw = np.frombuffer(f.read(), dtype="<i2")

rf = nthFrame(100, raw).astype(np.float32)   # (samples, scanlines)

# ---------------------- parameters ---------------------- #
fs = 40e6
f0 = 6.58e6
bw = 3.26e6

# ---------------------- RF → IQ ---------------------- #
ns, nlines = rf.shape
t = np.arange(ns) / fs

lo_i = np.cos(2 * np.pi * f0 * t)[:, None]
lo_q = -np.sin(2 * np.pi * f0 * t)[:, None]

i_raw = rf * lo_i
q_raw = rf * lo_q

# Low-pass filter (보수적 cutoff)
lpf = firwin(
    numtaps=101,
    cutoff=bw / 2,
    fs=fs
)

I = lfilter(lpf, 1.0, i_raw, axis=0)
Q = lfilter(lpf, 1.0, q_raw, axis=0)

iq = I + 1j * Q

# ---------------------- IQ → B-mode ---------------------- #
env = np.abs(iq)
env /= np.max(env)

bmode = 20 * np.log10(env + 1e-12)

# ---------------------- visualization ---------------------- #
plt.figure(figsize=(6, 8))
plt.imshow(
    bmode,
    cmap="gray",
    aspect="auto",
    vmin=-60,
    vmax=0
)
plt.colorbar(label="dB")
plt.xlabel("Scanline")
plt.ylabel("Sample")
plt.title("B-mode Image (IQ Demodulation)")
plt.tight_layout()
plt.show()
