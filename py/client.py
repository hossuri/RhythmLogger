import json
from json import JSONDecodeError
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import os
import cv2
import base64

URL = "http://localhost:8000/api/postOCR"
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

    success, buffer = cv2.imencode(".png", img)

    images.append(base64.b64encode(buffer).decode("utf-8"))

message = {"gameId": 0,
           "userId": 0,
           "images": images}

try:
    body = json.dumps(message).encode("utf-8")
    request = Request(
        URL,
        data=body,
        method="POST",
        headers={"Content-Type": "application/json"},
    )

    with urlopen(request, timeout=TIMEOUT) as response:
        print("POST Status:", response.status)
        response_body = response.read().decode("utf-8")

    response_message = json.loads(response_body)
    print(response_message)

except HTTPError as error:
    try:
        print("Status:", error.code)
        print("Response:", error.read().decode("utf-8"))
    finally:
        error.close()

except (URLError, TimeoutError) as error:
    print("POST API Serverへ接続できませんでした:", error)

except JSONDecodeError as error:
    print("JSONを解析できませんでした:", error)

except (KeyError, TypeError):
    print("想定したJSON形式ではありません")

except KeyboardInterrupt:
    print("\nCtrl+Cを受け取りました")
