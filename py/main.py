import os
import cv2
import json
import saitohkosuke
import time
from PIL import Image

cropTitle = (625, 40, 1500, 80)
cropDifficulty = (650, 105, 840, 160)
cropPerfect = (440, 630, 880, 700)
cropGreat = (440, 700, 880, 770)
cropGood = (440, 770, 880, 840)
cropBad = (440, 840, 880, 910)
cropMiss = (910, 840, 880, 980)

cropList = [cropTitle, cropDifficulty, cropPerfect, cropGreat, cropGood, cropBad, cropMiss]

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
    images.append(cv2.imread(i))

croppedImages = []

for i in images:
    img = Image.fromarray()
    tmp=[]
    for j in cropList:
        tmp.append(img.crop(j))
    croppedImages.append(tmp)


start = time.perf_counter()

print(saitohkosuke.createResponse(images, 0, 0, "solo"))

elapsed = time.perf_counter() - start
print(f"{elapsed:.4f} 秒")