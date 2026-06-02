import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, lfilter, hilbert
from utils import *
from constants import *

# ---------------------- data ---------------------- #
file_path = r"./data/PhantomData/uri_SpV1556_VpF192_FpA343_20071121103247.rfd"

with open(file_path, "rb") as f:
    f.seek(DATA_OFFSET)
    raw = np.frombuffer(f.read(), dtype="<i2")

rf = nthFrame(1, raw).astype(np.float32)   # (samples, scanlines)

# ---------------------- parameters ---------------------- #
fs = 40e6
f0 = 6.58e6
bw = 3.26e6

# ======================================================
# 1) Hilbert B-mode
# ======================================================
analytic = hilbert(rf, axis=0)
env_h = np.abs(analytic)
env_h /= np.max(env_h)
bmode_h = 20 * np.log10(env_h + 1e-12)

# ======================================================
# 2) IQ Demod B-mode
# ======================================================
ns, _ = rf.shape
t = np.arange(ns) / fs

lo_i = np.cos(2 * np.pi * f0 * t)[:, None]
lo_q = -np.sin(2 * np.pi * f0 * t)[:, None]

i_raw = rf * lo_i
q_raw = rf * lo_q

lpf = firwin(
    numtaps=101,
    cutoff=bw / 2,
    fs=fs
)

I = lfilter(lpf, 1.0, i_raw, axis=0)
Q = lfilter(lpf, 1.0, q_raw, axis=0)

iq = I + 1j * Q
env_iq = np.abs(iq)
env_iq /= np.max(env_iq)
bmode_iq = 20 * np.log10(env_iq + 1e-12)

# ======================================================
# Visualization (좌우 비교)
# ======================================================
vmin, vmax = -60, 0

plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.imshow(bmode_h, cmap="gray", aspect="auto", vmin=vmin, vmax=vmax)
plt.title("Hilbert B-mode")
plt.xlabel("Scanline")
plt.ylabel("Sample")

plt.subplot(1, 2, 2)
plt.imshow(bmode_iq, cmap="gray", aspect="auto", vmin=vmin, vmax=vmax)
plt.title("IQ Demod B-mode")
plt.xlabel("Scanline")

plt.tight_layout()
plt.show()
