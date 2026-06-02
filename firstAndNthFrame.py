import matplotlib.pyplot as plt
from utils import*

# ---------------------- data ---------------------- #
file_path  = r"./data/PhantomData/uri_SpV1556_VpF192_FpA343_20071121103247.rfd"
file_paths = r"./data/PhantomData/uri_SpV1556_VpF192_FpA343_*.rfd"


with open(file_path, "rb") as f:
    f.seek(DATA_OFFSET)
    raw = np.frombuffer(f.read(), dtype="<i2")

n_th_frame = int(input('프레임을 입력해주세요: '))

bmode1 = frameToBmode(
    nthFrame(1,raw)
)

bmode_N = frameToBmode(
    nthFrame(n_th_frame,raw)
)

plt.figure(figsize=(12,5))

plt.subplot(1,2,1)
plt.imshow(bmode1, cmap="gray", aspect="auto")
plt.title("Frame 1")
plt.xlabel("Vector (channel)")
plt.ylabel("Depth (samples)")
plt.colorbar()

plt.subplot(1,2,2)
plt.imshow(bmode_N, cmap="gray", aspect="auto")
plt.title(f'Frame {n_th_frame}')
plt.xlabel('Vector (channel)')
plt.ylabel('Depth (sampels)')
plt.colorbar()
plt.tight_layout()
plt.show()