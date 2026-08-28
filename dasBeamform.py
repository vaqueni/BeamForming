"""Delay-and-Sum(DAS) 빔포밍 구현 (PICMUS 평면파 채널 데이터 기준).

USTB의 +midprocess/das.m, +tools/matlab_beamformer.m 로직을 참고하여 Python/numpy로
포팅한 버전. 정확도(참조 결과와의 일치) 우선으로 작성했고, 아직 GPU 가속은
적용하지 않은 CPU 프로토타입이다.

알고리즘 순서 (das.m과 동일):
  1. RF 데이터를 fast-time(샘플) 축으로 hilbert 변환 -> analytic signal
     (raw RF를 그대로 지연·보간하면 진동이 심해 오차가 커지므로, USTB도
      먼저 analytic signal로 바꾼 뒤 지연·보간·합산한다.)
  2. 각 픽셀-채널 쌍의 수신 지연(receive delay) = 거리 / 음속
  3. 각 픽셀-평면파 쌍의 송신 지연(transmit delay) = z*cos(az) + x*sin(az)) / 음속
  4. 총 지연을 샘플 인덱스로 변환 후 선형보간으로 값을 뽑아 채널 합산(delay-sum)
  5. 여러 평면파 각도의 결과를 다시 합산(coherent compounding)
"""
import numpy as np
from scipy.signal import hilbert


def das_beamform(picmus, n_waves=None, apodization=None, verbose=True):
    """PICMUS 데이터를 DAS로 빔포밍한다.

    Parameters
    ----------
    picmus : uffLoader.load_picmus()의 반환값
    n_waves : 사용할 평면파 개수. None이면 75개 전부 coherent compounding.
              정수를 주면 가운데(0도 부근) 각도부터 그만큼만 사용
              (예: n_waves=1 -> 0도 단일 평면파로 빠르게 테스트).
    apodization : (N_channels,) 수신 아포다이제이션 가중치. None이면 전체 1(boxcar).

    Returns
    -------
    image : (N_pixels,) complex128, envelope 검출 전의 beamformed 신호
    """
    data = picmus["data"]                 # (N_waves, N_channels, N_samples)
    fs, t0, c = picmus["fs"], picmus["t0"], picmus["c"]
    elem_x = picmus["elem_x"]
    azimuth = picmus["azimuth"]
    scan_x, scan_z = picmus["scan_x"], picmus["scan_z"]

    N_waves_total, N_channels, N_samples = data.shape

    if n_waves is None:
        wave_idx = np.arange(N_waves_total)
    else:
        center = N_waves_total // 2
        half = n_waves // 2
        wave_idx = np.arange(center - half, center - half + n_waves)

    if apodization is None:
        apodization = np.ones(N_channels, dtype=np.float32)

    # 1) RF -> analytic signal (fast-time 축 = 마지막 축)
    analytic = hilbert(data, axis=-1)      # (N_waves, N_channels, N_samples) complex

    N_pixels = scan_x.shape[0]
    image = np.zeros(N_pixels, dtype=np.complex128)

    # 2) 수신 지연: (N_pixels, N_channels)
    receive_delay = np.sqrt((elem_x[None, :] - scan_x[:, None]) ** 2 +
                             scan_z[:, None] ** 2) / c

    for wi in wave_idx:
        az = azimuth[wi]

        # 3) 송신 지연(평면파): (N_pixels,)
        transmit_delay = (scan_z * np.cos(az) + scan_x * np.sin(az)) / c
        total_delay = receive_delay + transmit_delay[:, None]      # (N_pixels, N_channels)

        # 4) 지연 -> fractional 샘플 인덱스 -> 선형보간
        idx = (total_delay - t0) * fs
        idx0 = np.floor(idx).astype(np.int64)
        frac = idx - idx0
        valid = (idx0 >= 0) & (idx0 + 1 < N_samples)
        idx0c = np.clip(idx0, 0, N_samples - 2)

        wave_data = analytic[wi]                                   # (N_channels, N_samples)
        s0 = np.take_along_axis(wave_data, idx0c.T, axis=1).T      # (N_pixels, N_channels)
        s1 = np.take_along_axis(wave_data, idx0c.T + 1, axis=1).T

        sampled = s0 * (1 - frac) + s1 * frac
        sampled[~valid] = 0

        # 채널 합산 (receive)
        image += (sampled * apodization[None, :]).sum(axis=1)

        if verbose:
            print(f"wave {wi} ({np.degrees(az):+.1f}°) 처리 완료")

    return image


def to_bmode(image, x_axis, z_axis, dynamic_range=60):
    """빔포밍 결과(complex)를 정규화된 log-compressed B-mode 이미지로 변환한다.

    scan_x/scan_z의 픽셀 순서는 z가 먼저 변하는 MATLAB column-major 순서이므로
    (N_x, N_z)로 reshape한 뒤 전치해서 (depth, lateral) = (N_z, N_x) 형태로 맞춘다.
    """
    img2d = image.reshape(len(x_axis), len(z_axis)).T   # (N_z, N_x)
    envelope = np.abs(img2d)
    envelope_db = 20 * np.log10(envelope / envelope.max() + 1e-12)
    return np.clip(envelope_db, -dynamic_range, 0)
