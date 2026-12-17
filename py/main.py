import sys
import os
import cv2
import copy
import pyocr
import pyocr.builders
import PIL
import pytesseract
from PIL import Image

BASE_DIR = os.path.dirname(__file__)

pyocr.tesseract.TESSERACT_CMD = pyocr.tesseract.TESSERACT_CMD = r"C:\soft\Tesseract\tesseract.exe"

tools = pyocr.get_available_tools()
tool = tools[0]

titleBuilder = pyocr.builders.TextBuilder(tesseract_layout = 7)
scoreBuilder = pyocr.builders.TextBuilder(tesseract_layout = 1)

img1 = os.path.join(BASE_DIR, "img", "IMG_7561.PNG")
img2 = os.path.join(BASE_DIR, "img", "IMG_7562.PNG")
img3 = os.path.join(BASE_DIR, "img", "IMG_8068.PNG")
img4 = os.path.join(BASE_DIR, "img", "IMG_8069.PNG")
img5 = os.path.join(BASE_DIR, "img", "IMG_8070.PNG")
img6 = os.path.join(BASE_DIR, "img", "IMG_8071.PNG")

imgs = [img1, img2, img3, img4, img5, img6]

for i in range(len(imgs)):
    img = cv2.imread(imgs[i])

    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    th, img = cv2.threshold(img, 230, 255, cv2.THRESH_OTSU)

    #img = Image.fromarray(img)

    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img[610:980 ,440 : 880])
    cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img[40:80 ,625 : 1200])

    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img)

    img_title = img[40:80, 625:1500]

    img_int = img[610:980 ,440 : 880]

    img_title = Image.fromarray(img_title)
    img_int = Image.fromarray(img_int)

    #img = Image.open(os.path.join(BASE_DIR, "gray", str(i)+".png"))
    print("==================================================")
    print(tool.image_to_string(img_title, lang="jpn", builder = titleBuilder))
    print(tool.image_to_string(img_int, lang="eng", builder = scoreBuilder))
