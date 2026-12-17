import sys
import os
import cv2
import copy
import pyocr
import pyocr.builders
import PIL
import pytesseract
from PIL import Image
import difflib
#from decimal import Decimal, ROUND_HALF_UP
import json

songs =["六兆年と一夜物語", "千本桜", "メルト", "ワールドイズマイン", "テオ", "初音ミクの激唱", "Tell Your World", "星界ちゃんと可不ちゃんのおつかい合騒曲", "初音ミクの消失", "ÅMARA(大未来電脳)"]
hantei = ["PERFECT", "GREAT", "GOOD", "BAD", "MISS"]

BASE_DIR = os.path.dirname(__file__)

pyocr.tesseract.TESSERACT_CMD = pyocr.tesseract.TESSERACT_CMD = r"C:\soft\Tesseract\tesseract.exe"

tools = pyocr.get_available_tools()
tool = tools[0]

titleBuilder = pyocr.builders.TextBuilder(tesseract_layout = 7)
scoreBuilder = pyocr.builders.TextBuilder(tesseract_layout = 7)

img1 = os.path.join(BASE_DIR, "img", "IMG_7561.PNG")
img2 = os.path.join(BASE_DIR, "img", "IMG_7562.PNG")
img3 = os.path.join(BASE_DIR, "img", "IMG_8068.PNG")
img4 = os.path.join(BASE_DIR, "img", "IMG_8069.PNG")
img5 = os.path.join(BASE_DIR, "img", "IMG_8070.PNG")
img6 = os.path.join(BASE_DIR, "img", "IMG_8071.PNG")
img7 = os.path.join(BASE_DIR, "img", "IMG_8140.PNG")

imgs = [img1, img2, img3, img4, img5, img6, img7]

for i in range(len(imgs)):
    img = cv2.imread(imgs[i])

    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img[105:160 ,650 : 840])

    th, img = cv2.threshold(img, 160, 255, cv2.THRESH_BINARY)

    cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img)

    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img[630:980 ,680 : 860])
    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img[40:80 ,625 : 1200])

    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img)

    img_title = img[40:80, 625:1500]

    img_int = img[610:980 ,440 : 880]
    ue = 630
    sita= 700

    img_title = Image.fromarray(img_title)
    img_int = Image.fromarray(img_int)

    maxCombo =0
    APScore =0
    FCScore =0

    judge = []

    judgementJson = {}

    hantei = ["PERFECT", "GREAT", "GOOD", "BAD", "MISS"]

    #img = Image.open(os.path.join(BASE_DIR, "gray", str(i)+".png"))
    print("==================================================")
    title= tool.image_to_string(img_title, lang="jpn", builder = titleBuilder)
    diff = tool.image_to_string(Image.fromarray(img[105:160, 650:840]), lang="eng", builder=titleBuilder)
    matches = difflib.get_close_matches(title, songs, n=1, cutoff=0.0)
    title = matches[0] if matches else None
    print(title)
    for i in range (5):
        img_int = img[ue+74*i: sita+70*i, 680: 860]
        img_int = Image.fromarray(img_int)
        count = int(tool.image_to_string(img_int, lang="eng", builder = scoreBuilder))
        judge.append(count)
        judgementJson[hantei[i]] = count

        maxCombo += count
        APScore += count*(4-i)

    FCScore = APScore - judgementJson["PERFECT"]
    maxAP = maxCombo*4
    maxFC = maxCombo*3

    APrate = round(100*float(APScore)/maxAP, 3)
    FCrate = round(100*float(FCScore)/maxFC, 3)

    if APrate == 100:
        lamp = "AP"
    elif FCrate == 100:
        lamp = "FC"
    else:
        lamp = None
    hina= {"gameId": 0,
           "userId": 0,
           "songTitle": title,
           "difficulty": diff,
           "playMode": None,
           "judgementJson": judgementJson,
           "APScore": APScore,
           "APrate": APrate,
           "FCScore": FCScore,
           "FCRate": FCrate,
           "lamp": None,
           "playedAt": "2000-01-01"}

    print(hina)

