import numpy as np
import matplotlib.pyplot as plt
from IQTransform import iq

# iq : 앞에서 계산된 IQ 신호 (samples, scanlines)

# ---------------------- phase ---------------------- #
phase = np.angle(iq)          # [-pi, pi]

# 필터 지연 구간 제거 (권장)
delay = (101 - 1) // 2
phase = phase[delay:, :]

# ---------------------- visualization ---------------------- #
plt.figure(figsize=(6, 8))
plt.imshow(
    phase,
    cmap="twilight",          # 위상에 적합한 cyclic colormap
    aspect="auto",
    vmin=-np.pi,
    vmax=np.pi
)
plt.colorbar(label="Phase [rad]")
plt.xlabel("Scanline")
plt.ylabel("Sample")
plt.title("IQ Phase Map")
plt.tight_layout()
plt.show()
