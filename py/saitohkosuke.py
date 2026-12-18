import cv2
import pyocr
import pyocr.builders
from PIL import Image
import difflib
from decimal import Decimal, ROUND_DOWN
import numpy as np

songs = ["六兆年と一夜物語", "千本桜", "メルト", "ワールドイズマイン", "テオ", "初音ミクの激唱", "Tell Your World", "星界ちゃんと可不ちゃんのおつかい合騒曲", "初音ミクの消失", "ÅMARA(大未来電脳)", "ULTIM@TE☆BE∀M!!", "M@GICAL☆CURE! LOVE ♥ SHOT!", "初音狂奏曲第01番「彗惺」", "地球最後の告白を"]
difficulties = ["EASY", "NORMAL", "HARD", "EXPERT", "MASTER", "APPEND"]
hantei = ["PERFECT", "GREAT", "GOOD", "BAD", "MISS"]

pyocr.tesseract.TESSERACT_CMD = r"C:\soft\Tesseract\tesseract.exe"

tools = pyocr.get_available_tools()
tool = tools[0]

titleBuilder = pyocr.builders.TextBuilder(tesseract_layout = 7)
diffBuilder = pyocr.builders.TextBuilder(tesseract_layout = 7)
scoreBuilder = pyocr.builders.TextBuilder(tesseract_layout = 7)
scoreBuilder.tesseract_configs.append("tessedit_char_whitelist=0123456789")

def matchStr(text, list):
    matches = difflib.get_close_matches(text, list, n=1, cutoff=0.0)
    return matches[0] if matches else None

def OCRResult(img):
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    difficulty = tool.image_to_string(Image.fromarray(img[105:160, 650:840]), lang="eng", builder=diffBuilder)

    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img[105:160 ,650 : 840])

    th, img = cv2.threshold(img, 160, 255, cv2.THRESH_BINARY)

    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img)

    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img[630:980 ,680 : 860])
    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img[40:80 ,625 : 1200])

    #cv2.imwrite(os.path.join(BASE_DIR, "gray", str(i)+".png"), img)

    img_title = img[40:80, 625:1500]
    #img_int = img[610:980 ,440 : 880]
    
    top = 630
    bottom = 700

    img_title = Image.fromarray(img_title)
    #img_int = Image.fromarray(img_int)

    maxCombo = 0
    APScore = 0
    FCScore = 0

    judge = []

    judgementJson = {}

    title= tool.image_to_string(img_title, lang="jpn", builder = titleBuilder)
    title = matchStr(title, songs)
    difficulty = matchStr(difficulty, difficulties)

    for i in range (5):
        img_int = img[top+70*i: bottom+70*i, 680: 860]
        img_int = Image.fromarray(img_int)
        raw_text = tool.image_to_string(img_int, lang="eng", builder = scoreBuilder)
        digits = "".join(filter(str.isdigit, raw_text))
        count = int(digits) if digits else 0       
        judge.append(count)
        judgementJson[hantei[i]] = count

        maxCombo += count
        APScore += count*(4-i)

    FCScore = APScore - judgementJson["PERFECT"]
    maxAP = maxCombo*4
    maxFC = maxCombo*3

    APrate = float(Decimal(str(100*float(APScore)/maxAP)).quantize(Decimal("0.001"), rounding = ROUND_DOWN))
    FCrate = float(Decimal(str(100*float(FCScore)/maxFC)).quantize(Decimal("0.001"), rounding = ROUND_DOWN))

    if APrate == 100:
        lamp = 2
    elif FCrate == 100:
        lamp = 1
    else:
        lamp = 0

    hina= {
        #"gameId": gameId,
        #"userId": userId,
        "songTitle": title,
        "difficulty": difficulty,
        #"playMode": playMode,
        "PERFECT": judgementJson["PERFECT"],
        "GREAT": judgementJson["GREAT"],
        "GOOD": judgementJson["GOOD"],
        "BAD": judgementJson["BAD"],
        "MISS": judgementJson["MISS"],
        "APScore": APScore,
        "APrate": APrate,
        "FCScore": FCScore,
        "FCRate": FCrate,
        "lamp": lamp
    }

    return hina

def createResponse(images):
    listJson = []
    for i in images:
        #imgBytes = base64.b64decode(i)
        np_arr = np.frombuffer(i, dtype=np.uint8)
        img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        listJson.append(OCRResult(img))

    return listJson