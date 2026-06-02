import numpy as np
import matplotlib.pyplot as plt

def hilbert_transform_manual(x):
    N = len(x)
    Xf = np.fft.fft(x)

    H = np.zeros(N)
    if N % 2 == 0:
        H[0] = 1
        H[N//2] = 1
        H[1:N//2] = 2
    else:
        H[0] = 1
        H[1:(N+1)//2] = 2

    analytic_signal = np.fft.ifft(Xf * H)
    return np.imag(analytic_signal)

# 테스트 신호
t = np.linspace(0, 1, 500, endpoint=False)
x = np.sin(2 * np.pi * 5 * t)

# Hilbert transform 직접 구현
hilbert_result = hilbert_transform_manual(x)

# 시각화
plt.plot(t, x, label='Original Signal')
plt.plot(t, hilbert_result, label='Hilbert Transform')
plt.legend()
plt.title('Hilbert Transform (Manual FFT Method)')
plt.grid()
plt.show()