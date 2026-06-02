import cv2
import glob


img_files = sorted(glob.glob("./frames/stable/uri_SpV1556_VpF192_FpA343_*.png"))


sample = cv2.imread(img_files[0])
height, width, _ = sample.shape

fps = 7  # 원하는 fps 지정

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter("./frames/stable//output.mp4", fourcc, fps, (width, height))


for img_path in img_files:
    frame = cv2.imread(img_path)
    video.write(frame)

video.release()
print("output.mp4 생성 완료")