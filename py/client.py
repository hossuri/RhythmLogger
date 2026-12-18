import requests
import os
import cv2
import time

URL = "http://localhost:5173/api/results/ocr"
TIMEOUT = 60

BASE_DIR = os.path.dirname(__file__)

img1 = os.path.join(BASE_DIR, "img", "IMG_7561.PNG")
img2 = os.path.join(BASE_DIR, "img", "IMG_7562.PNG")
img3 = os.path.join(BASE_DIR, "img", "IMG_8068.PNG")
img4 = os.path.join(BASE_DIR, "img", "IMG_8069.PNG")
img5 = os.path.join(BASE_DIR, "img", "IMG_8070.PNG")
img6 = os.path.join(BASE_DIR, "img", "IMG_8071.PNG")
img7 = os.path.join(BASE_DIR, "img", "IMG_8140.PNG")
img8 = os.path.join(BASE_DIR, "img", "IMG_8142.PNG")
img9 = os.path.join(BASE_DIR, "img", "IMG_8143.PNG")
img10 = os.path.join(BASE_DIR, "img", "IMG_8144.PNG")
img11 = os.path.join(BASE_DIR, "img", "IMG_8146.PNG")

imgs = [img1, img2, img3, img4, img5, img6, img7, img8, img9, img10, img11]
images = []

for i in imgs:
    img = cv2.imread(i)

    ok, buf = cv2.imencode(".png", img)

    images.append(("images", ("images", buf.tobytes(), "image/png")))

start = time.perf_counter()

res = requests.post(URL, files=images)

end=time.perf_counter()
print(res.json()["body"])

print("{:.2f}".format((end-start)))