import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# 1️⃣ 샘플 신호 준비
# -----------------------------
N = 8
n = np.arange(N)
x = np.cos(2*np.pi*1*n/N) + 0.5*np.cos(2*np.pi*2*n/N)
Xf = np.fft.fft(x)

# -----------------------------
# 2️⃣ Hilbert 필터 설계
# -----------------------------
h = np.zeros(N)
h[0] = 1
h[N//2] = 1
h[1:N//2] = 2

# -----------------------------
# 3️⃣ 필터 적용
# -----------------------------
Zf = Xf * h

# -----------------------------
# 4️⃣ 시각화
# -----------------------------
fig, ax = plt.subplots(3, 1, figsize=(10, 7))

# (1) 원본 스펙트럼 크기
ax[0].stem(np.arange(N), np.abs(Xf), basefmt=" ")
ax[0].set_title("Original FFT Magnitude |Xf|")
ax[0].set_ylabel("Magnitude")
ax[0].grid(True)

# (2) Hilbert 필터 응답
ax[1].stem(np.arange(N), h, basefmt=" ")
ax[1].set_title("Hilbert Filter h[k]")
ax[1].set_ylabel("h[k]")
ax[1].grid(True)

# (3) 필터 적용 후 스펙트럼
ax[2].stem(np.arange(N), np.abs(Zf), basefmt=" ")
ax[2].set_title("Filtered Spectrum |Xf * h|")
ax[2].set_xlabel("Frequency bin k")
ax[2].set_ylabel("Magnitude")
ax[2].grid(True)

plt.tight_layout()
plt.show()