import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# 1. 신호 생성
# ----------------------------
t = np.linspace(0, 1, 1000)
A = 1 + 0.5 * np.sin(2 * np.pi * 2 * t)   # 천천히 변하는 진폭
carrier = np.cos(2 * np.pi * 20 * t)      # 고주파 반송파
x = A * carrier

# ----------------------------
# 2. Hilbert Transform 직접 구현 (FFT 방식)
# ----------------------------
N = len(x)
# fft를 두번하는게 아니라 fft 라는 패키지 않에 fft 라는 모듈이 존재한다.
Xf = np.fft.fft(x)

# 주파수 응답 설계 (Hilbert 필터 역할)
h = np.zeros(N)
if N % 2 == 0:
    h[0] = 1
    h[N//2] = 1
    h[1:N//2] = 2
else:
    h[0] = 1
    h[1:(N+1)//2] = 2
print(f'h: {h}')
# 주파수영역에서 곱하고 역FFT
print(f'Xf: {Xf}')
analytic_signal = np.fft.ifft(Xf * h)
hilbert_signal = np.imag(analytic_signal)
envelope = np.abs(analytic_signal)
# envelope = np.abs(hilbert_signal)

# ----------------------------
# 3️⃣ 시각화
# ----------------------------
plt.figure(figsize=(10, 6))
plt.plot(t, x, label='Original Signal', linewidth=1)
plt.plot(t, envelope, 'r', label='Envelope |Hilbert|', linewidth=2)
# plt.plot(t, -envelope, 'r', linestyle='--', alpha=0.5)
plt.plot(t, hilbert_signal, 'g', label='Hilbert Transform (90° shifted)')
plt.legend()
plt.title('Hilbert Transform via FFT')
plt.xlabel('Time [s]')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()
