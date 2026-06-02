import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import hilbert

# -----------------------------------------
# 1️⃣ 가상의 2D 신호 생성 (깊이축 + 채널축)
# -----------------------------------------
depth = 300     # 세로 방향 (시간축)
channels = 50   # 가로 방향 (공간축)

t = np.linspace(0, 1, depth)
x = np.cos(2 * np.pi * 20 * t) * np.hanning(depth)  # 진폭이 줄어드는 코사인파

# 각 채널마다 약간의 위상 차이를 줘서 2D 신호처럼 만듦
frame = np.array([np.roll(x, i*2) for i in range(channels)]).T

# -----------------------------------------
# 2️⃣ Hilbert 변환 (깊이축, axis=0)
# -----------------------------------------
analytic = hilbert(frame, axis=0)
envelope = np.abs(analytic)  # 포락선 검출

# -----------------------------------------
# 3️⃣ 시각화
# -----------------------------------------
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(frame, cmap='gray', aspect='auto')
plt.title("Original RF-like frame")
plt.xlabel("Channel")
plt.ylabel("Depth")

plt.subplot(1,2,2)
plt.imshow(envelope, cmap='gray', aspect='auto')
plt.title("Envelope after Hilbert(axis=0)")
plt.xlabel("Channel")
plt.ylabel("Depth")

plt.tight_layout()
plt.show()