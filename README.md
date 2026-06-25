# Ultrasound RF Data Processing

Insana Lab에서 공개한 RF 초음파 데이터셋을 기반으로, MATLAB 기반 DAS(Delay-and-Sum) 빔포밍 파이프라인을 Python으로 재구현한 스터디 프로젝트입니다.
노이즈 최소화 및 Speckle 제거 알고리즘 적용을 목표로 합니다.

---

## 데이터셋

- **출처**: Insana Lab RF Ultrasound Data (공개 데이터셋)
- **포맷**: `.rfd` 바이너리 파일
- **구조**: 하나의 파일에 343 프레임이 세로(depth 축)로 직렬(cascade)되어 저장
- **파라미터**

| 항목 | 값 |
|---|---|
| Samples per Vector | 1,556 |
| Vectors per Frame | 192 |
| Frames per Acquisition | 343 |
| Sampling Frequency | 40 MHz |
| Center Frequency | 6.58 MHz |
| Bandwidth | 3.26 MHz |

---

## 프로젝트 구조

```
.
├── constants.py          # 데이터 파싱 상수 (offset, frame 크기, 주파수 등)
├── utils.py              # 공용 유틸 함수 (nthFrame, frameToBmode 등)
│
├── toPNG.py              # 직렬된 전체 프레임을 PNG로 저장
├── paddingList.py        # padding 위치를 탐지하여 paddinglist.txt 생성
├── paddinglist.txt       # padding y축 인덱스 목록
├── cutByPadding.py       # padding 인덱스 기준으로 프레임 분리 및 PNG 저장
│
├── stableFrame.py        # padding 없는 안정 프레임만 추출
├── noPaddinglist.py      # 안정 프레임 인덱스 목록 생성
│
├── IQTransform.py        # RF → IQ 복조 및 B-mode 영상 생성
├── IQ-constantFind.py    # Hilbert vs IQ Demod B-mode 비교 시각화
├── phasemap.py           # IQ 신호의 위상맵 시각화
│
├── firstAndNthFrame.py   # 1번 프레임과 N번 프레임 비교 시각화
├── png_to_mp4.py         # 저장된 PNG 프레임들을 mp4 영상으로 변환
│
├── 1106hilbertToAmp.py       # Hilbert Transform 원리 시각화 (1D)
├── 1106_hilbertvisualation.py # Hilbert 필터 FFT 적용 단계 시각화
├── Hilbert2DEx.py            # 2D RF 프레임에 대한 Hilbert 적용 예시
└── testtest.py               # Hilbert Transform 직접 구현 테스트
```

---

## 파이프라인

### 1단계 — 직렬 프레임 확인

`toPNG.py`를 실행하면 343개 프레임이 세로로 이어붙은 전체 이미지를 PNG로 저장합니다.
프레임 사이에 **단색 padding 행**이 삽입되어 있어 경계가 어긋나 보입니다 (고장난 필름 영화 같은 현상).

### 2단계 — Padding 위치 탐지

`paddingList.py`가 각 프레임의 depth 행(row)을 순회하며, 중앙부(25~75% 열) 픽셀의 표준편차가 `0.01` 미만인 행을 padding으로 판별합니다.
탐지된 y축 인덱스를 누적 오프셋과 함께 `paddinglist.txt`에 저장합니다.

> padding 경계 상하단에 픽셀 밀림 현상이 발생할 수 있어, 중앙부 픽셀만을 기준으로 판별합니다.

### 3단계 — 프레임 분리 저장

`cutByPadding.py`가 전체 직렬 프레임을 하나의 배열로 합친 뒤,
`paddinglist.txt`의 인덱스를 경계로 잘라내어 각 프레임을 개별 PNG로 저장합니다.

### 4단계 — 안정 프레임 추출 (선택)

`stableFrame.py`는 padding이 위에서 아래로 한 번 지나간 직후의 프레임, 즉 padding 없이 완전한 영상이 시작되는 지점만 추출합니다.
추출 결과 동일 영상으로 판단되어, 현재는 3단계 방식을 주 파이프라인으로 사용합니다.

### 5단계 — IQ 복조 및 B-mode 생성

`IQTransform.py`에서 RF 신호를 IQ 복조하여 B-mode 영상을 생성합니다.

1. RF 신호에 중심주파수(6.58 MHz) 로컬 오실레이터를 곱하여 I/Q 채널 분리
2. FIR 저역통과 필터(cutoff = BW/2 = 1.63 MHz, 101 tap) 적용
3. 복소 포락선의 절댓값으로 Envelope 추출
4. `20·log₁₀` 변환으로 dB 스케일 B-mode 영상 생성

`IQ-constantFind.py`에서 Hilbert 방식과 IQ 복조 방식의 B-mode를 나란히 비교할 수 있습니다.

### 6단계 — 영상 변환

`png_to_mp4.py`로 저장된 PNG 프레임을 mp4 영상으로 변환합니다 (기본 7fps).

---

## 주요 함수 (utils.py)

| 함수 | 설명 |
|---|---|
| `nthFrame(n, raw)` | raw 데이터에서 n번째 프레임을 `(SAMPLES, VECTORS)` 배열로 반환 |
| `frameToBmode(frame)` | Hilbert 변환 → Envelope → log 스케일 B-mode 반환 |
| `nthFrameImg(n, raw)` | n번째 프레임의 B-mode 이미지 반환 |
| `cascade_all_frames(raw)` | 전체 프레임을 세로로 이어붙인 배열 반환 |

---

## 실행 순서

```bash
# 1. 직렬 프레임 확인
python toPNG.py

# 2. Padding 위치 탐지 → paddinglist.txt 생성
python paddingList.py

# 3. 프레임 분리 및 PNG 저장
python cutByPadding.py

# 4. IQ B-mode 영상 생성
python IQTransform.py

# 5. PNG → mp4 변환
python png_to_mp4.py
```

---

## 의존 라이브러리

```
numpy
scipy
matplotlib
opencv-python
```

```bash
pip install numpy scipy matplotlib opencv-python
```

---

## 참고

- 데이터셋: [Insana Lab, UIUC](http://acoustics.beckman.illinois.edu/ultrasound/data)
- 원본 MATLAB 파싱 스크립트: `untitled.m` (`URIfileheader` 기반)
