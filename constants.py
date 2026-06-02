# raw 데이터에 대한 정보가 들어있습니다.

DATA_OFFSET = 22410 + 8      # '00db' 위치 + 태그/길이(8바이트)
VECTOR_HEADER = 32           # per vector 헤더
SAMPLES = 1556          # 실제 유효 샘플 수
VECTORS = 192 
BYTES_PER_SAMPLE = 2
FRAME = 343

samples_per_vector = VECTOR_HEADER + SAMPLES
frame_size = samples_per_vector * VECTORS
whole_frame_size = frame_size*FRAME

SAMPLING_FREQ = 40e6
CENTER_FREQ   = 6.58e6
BANDWIDTH     = 3.26e6
