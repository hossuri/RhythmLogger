import os
import cv2
import time
import copy
import pyocr
import pyocr.builders
import PIL
from PIL import Image, ImageFont, ImageDraw, ImageOps
import numpy as np
import xlwings as xw
import string
import re
from pathlib import Path
import track_txt
import pyperclip

TESSERACT_PATH = "C:\Program Files\Tesseract-OCR" #インストールしたTesseract-OCRのpath
TESSDATA_PATH = "C:\Program Files\Tesseract-OCR\tessdata" #tessdataのpath

os.environ["PATH"] += os.pathsep + TESSERACT_PATH
os.environ["TESSDATA_PREFIX"] = TESSDATA_PATH

pyocr.tesseract.TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

sokuji_lang = "eng"

track_dict = track_txt.track_dict

tools = pyocr.get_available_tools()
tool = tools[0]

builder = pyocr.builders.TextBuilder(tesseract_layout = 7)

bit_point = [0, 50, 100, 150, 200, 250, 300, 350, 400, 450, 500, 550]
result_place = [0, 51, 101, 151, 201, 251, 300, 351, 401, 451, 501, 551]


wb = xw.Book("main.xlsx")
wb.activate()
ws = wb.sheets["入力"]
ws.activate()

frame_count = 0

race_count = 0

frame_result_num = []
frame_result_img = []


sokuji_format = 0

sokuji_data = []
race_left = 0

sokuji_sheat_true = []

tessedit_char_whitelist = "0123456789-\'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


now_track = "none"
default_track = "none"


def table_output(default_track):
    original_image_name = os.path.join("table_img", default_track + ".png")
    copied_image_name  = r"output\table.png"

    img_track = Image.open(original_image_name)

    copy_img = img_track.copy()
    draw = ImageDraw.Draw(copy_img)
    copy_img.save(copied_image_name)
    #print(default_track)


table_output("none")


if input("即時(y/n)") != "":

    #wb.activate()
    #ws.activate()

    #xw.Range((10,2), (22, 13)).value = ""

    race_left = int(xw.Range("O23").value)
    race_count = 12 - race_left

    sokuji_data = xw.Range("B10:M21").value

    sokuji_format = int(xw.Range("B1").value)

    sokuji_tag_data = xw.Range((6, 2), (6, 12//sokuji_format + 1)).value

    sokuji_tag = []

    for i in sokuji_tag_data:
        sokuji_tag.append(str(i).upper())
    

    #print(sokuji_format)
    #print(sokuji_tag)

    sokuji_tag_sorted = sorted(sokuji_tag, key = len, reverse = True)
    tag_max_len = len(sokuji_tag_sorted[0])

    tag_range = list(range(12// sokuji_format))



    tag_head = []
    tag_tail = []


    tag_tail_input = input("しっぽたぐ").upper().split(" ")
    for i in sokuji_tag:
        if  i in tag_tail_input:
            tag_tail.append(i)

        else:
            tag_head.append(i)

    tag_tail_dict = {}


    
    for i in range(1, tag_max_len):
        tag_same_len =[]
        for j in sokuji_tag:
            tag_same_len.append(j[:i])

        tag_range_remove = []

        for k in tag_range:
            if tag_same_len.count(tag_same_len[k]) == 1:

                if sokuji_tag[k] in tag_head:
                    tag_head[tag_head.index(sokuji_tag[k])] = tag_same_len[k]
                    sokuji_tag[k] = tag_same_len[k]

                #else:
                    #tag_tail[tag_tail.index(sokuji_tag[k])] = tag_same_len[k]
                    #tag_tail_dict[tag_same_len[k]] = len(sokuji_tag[k])
                    
                    
                #sokuji_tag[k] = tag_same_len[k]
                tag_range_remove.append(k)


        for k in tag_range_remove:
            tag_range.remove(k)


        if tag_range == []:
            break



    xw.Range("B7").value = sokuji_tag

            

    for i in sokuji_tag:
        for j in list(i):
            if not j in tessedit_char_whitelist:
                tessedit_char_whitelist = j + tessedit_char_whitelist


    if not tag_head == []:
        tag_head = sorted(tag_head, key = len, reverse = True)
        head_max_len = len(tag_head[0])
    

    if not tag_tail == []:
        tag_tail = sorted(tag_tail, key = len, reverse = True)
        tail_max_len = len(tag_tail[0])


    if sokuji_format == 6:
        img_rng = "AA50:AE51"

    else:
        img_rng = "AH55:AR58"

    png_paste = False

    while png_paste == False:
                    
        try:
            sokuji_img = xw.Range(img_rng).to_png(r"output\sokuji.png")
                        
        except OSError:
            png_paste = False

        else:
            png_paste = True

    print("即時あり")

    if input("sheat?") != "":

        for i in range(12//sokuji_format):
            sokuji_sheat_true.append("")

        print("sheatあり")

    else:
        print("sheatなし")

                
    #ws.activate()


    print(xw.Range(("J1")).value)



else:
    print("即時なし")

#f = open(r"C:\soft\Tesseract\tessdata\configs\streaming", "w")
#f.write('tessedit_char_whitelist ' + tessedit_char_whitelist)
#f.close()



#builder.tesseract_configs.append("-c")
#builder.tesseract_configs.append('tessedit_char_whitelist ="' + tessedit_char_whitelist + '"')

#builder.tesseract_configs.append("streaming")
#print(builder.tesseract_configs)



cap = cv2.VideoCapture(1)
cap.set(cv2.CAP_PROP_FPS, 4.0)
#print(cap.get(cv2.CAP_PROP_FPS))

print("====================読み取り開始====================")

while(cap.isOpened()):
    ret, frame = cap.read()
    if ret == True:

        #cv2.imshow("Capture Live", frame)

        #frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        #th, frame = cv2.threshold(frame, 100, 255, cv2.THRESH_OTSU)

        
        #即時
        #112をとる
        frame_1 = frame[111 : 176, 1118: 1170]
        frame_12 = frame[1222 : 1287, 1092 : 1144]
        frame_112 = cv2.hconcat([frame_1, frame_12])

        frame_112 = cv2.cvtColor(frame_112, cv2.COLOR_BGR2GRAY)
        th, frame_112 = cv2.threshold(frame_112, 100, 255, cv2.THRESH_OTSU)
        frame_112 = 255 - frame_112
        #cv2.imshow("Cep", frame_112)
        

        if 0 == frame_112[0, 0]:
            frame_112_me = frame_112[0 : 83, 0 : 52]

            frame_112_me = 255 - frame_112_me

            frame_112[0 : 83, 0 : 52] = frame_112_me


        if 0 == frame_112[0, 104]:#ここまで
            frame_112_me = frame_112[0 : 64, 40 : 131]

            frame_112_me = 255 - frame_112_me

            frame_112[0 : 64, 40 : 131] = frame_112_me
                    


        cv2.imwrite(r"capture\race_112.png", frame_112)

        #cv2.imshow("Cap", frame_112)

        img_org = Image.open(r"capture\race_112.png")
        
        result_112 = tool.image_to_string(img_org, lang="eng", builder = builder)
        #result_112 = pytesseract.image_to_string(img_org, lang="eng", config = '--psm 6 --oem 3 -c tessedit_char_whitelist = "' + tessedit_char_whitelist + '"')

        result_112 = result_112.replace(" ", "")


        if result_112 == "112":
            if now_track != "none":
                table_output("none")        #アイテムテーブル消して即時
                now_track = "none"


            if sokuji_format != 0 and race_count != 12:
                
                frame_result_1 = frame[85 : 135, 1010 : 1380]
                frame_result_2 = frame[165 : 215, 1010 : 1380]
                frame_result_3 = frame[245 : 295, 1010 : 1380]
                frame_result_4 = frame[320 : 370, 1010 : 1380]
                frame_result_5 = frame[395 : 445, 1010 : 1380]
                frame_result_6 = frame[475 : 525, 1010 : 1380]
                frame_result_7 = frame[555 : 605, 1010 : 1380]
                frame_result_8 = frame[630 : 680, 1010 : 1380]
                frame_result_9 = frame[710 : 760, 1010 : 1380]
                frame_result_10 = frame[790 : 840, 1010 : 1380]
                frame_result_11 = frame[865 : 915, 1010 : 1380]
                frame_result_12 = frame[940 : 990, 1010 : 1380]

                frame_result_list = [frame_result_1,frame_result_2,frame_result_3,frame_result_4,frame_result_5,frame_result_6,frame_result_7,frame_result_8,frame_result_9,frame_result_10,frame_result_11,frame_result_12]

                #白黒→結合（逆でもいいかも）

                for i in range(len(frame_result_list)):
                    frame_result = frame_result_list[i]
                    frame_result = cv2.cvtColor(frame_result, cv2.COLOR_BGR2GRAY)
                    th, frame_result_bw = cv2.threshold(frame_result, 250, 255, cv2.THRESH_OTSU)
                    minVal, maxVal, minLoc, maxLoc = cv2.minMaxLoc(frame_result_bw)

                    if minLoc == (0, 0):
                        frame_result_bw = 255 - frame_result_bw

                    else:
                        th, frame_result_bw = cv2.threshold(frame_result, 20, 255, cv2.THRESH_OTSU)


                    frame_result_list[i] = frame_result_bw



                    
                frame_result = cv2.vconcat(frame_result_list)

                

                png_file = str(len(frame_result_num)) + ".png"

                frame_result = np.clip(frame_result * 255, a_min = 0, a_max = 255).astype(np.uint8)

                cv2.imwrite(os.path.join("result_frames", png_file), frame_result)

                frame_result_num.append(str(len(frame_result_num)))


                if len(frame_result_num) == 3:

                    #for i in frame_result_num:
                        #img = cv2.imread(os.path.join("result_frames", i + ".png"))
                        #frame_result_img.append(img)

                    frame_result_img.append(cv2.imread(os.path.join("result_frames", "0.png")))
                    frame_result_img.append(cv2.imread(os.path.join("result_frames", "1.png")))
                    frame_result_img.append(cv2.imread(os.path.join("result_frames", "2.png")))
                    #frame_result_img.append(cv2.imread(os.path.join("result_frames", "3.png")))
                    #frame_result_img.append(cv2.imread(os.path.join("result_frames", "4.png")))

                    num_img = len(frame_result_img)

                    imgs = np.array(frame_result_img)
                    assert imgs.ndim == 4

                    mean_img = imgs.mean(axis = 0)


                    frame_result_num.clear()
                    frame_result_img.clear()

                    cv2.imwrite(r"capture\race_result.png", mean_img)

                    mean_img = cv2.imread(r"capture\race_result.png")

                    

                    mean_img = cv2.cvtColor(mean_img, cv2.COLOR_BGR2GRAY)
                    th, mean_img = cv2.threshold(mean_img, 5, 255, cv2.THRESH_OTSU)


            

                    #cv2.imshow("Capture Live", frame_result)

                    cv2.imwrite(r"capture\race_result.png", mean_img)

                    result_result = []

                    img_org = Image.open(r"capture\race_result.png")

                    #for i in range(len(result_place)):
                        #result_result_i = tool.image_to_string(img_org.crop((0, result_place[i], 370, result_place[i]+50)), lang="eng", builder = builder)
                        #result_result.append(result_result_i.replace(" ","").replace("\n", "").upper())

                    
                    
                    result_result.append(tool.image_to_string(img_org.crop((0, 0, 370, 50)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 50, 370, 100)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 100, 370, 150)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 150, 370, 200)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 200, 370, 250)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 250, 370, 300)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 300, 370, 350)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 350, 370, 400)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 400, 370, 450)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 450, 370, 500)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 500, 370, 550)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())
                    result_result.append(tool.image_to_string(img_org.crop((0, 550, 370, 600)), lang = sokuji_lang, builder = builder).replace(" ","").replace("\n", "").upper())


                    #print(result_result)

                    position_list = []

                    sokuji_sheat = copy.copy(sokuji_sheat_true)


                    for i in range(len(result_result)):
                        position_list.append("")
                        for j in sokuji_tag:

                            if j in tag_head and result_result[i][:len(j)] == j:
                                position_list[i] = j
                                if not len(sokuji_sheat) == 0:
                                    sokuji_sheat[sokuji_tag.index(j)] += str(i + 1)

                                break

                            elif j in tag_tail and result_result[i][-len(j):] == j:

                            #elif j in tag_tail and result_result[i][- tag_tail_dict[j]:][:len(j)] == j:
                                position_list[i] = j
                                if not len(sokuji_sheat) == 0:
                                    sokuji_sheat[sokuji_tag.index(j)] += str(i + 1)

                                break


                    if xw.sheets.active.name != "入力":
                        ws.activate()


                    xw.Range((10, race_count + 2), transpose = True). value = position_list

                    #print(position_dict)
                


                    #wb.activate()
                    #ws.activate()



                    #wb.save()


                    if xw.Range((23, race_count + 2)).value != "><":
                        if sokuji_format == 6:
                            img_rng = "AA50:AE51"

                        else:
                            img_rng = "AH55:AR58"

                        png_paste = False

                        while png_paste == False:
                    
                            try:
                                sokuji_img = xw.Range(img_rng).to_png(r"output\sokuji.png")
                        
                            except OSError:
                                png_paste = False

                            else:
                                png_paste = True

                        #ws.activate()

                        sokuji_txt = xw.Range(("J1")).value

                        print(sokuji_txt)


                        txt_paste = False

                        if not len(sokuji_sheat) == 0:

                            sokuji_txt = ""
                            
                            for i in sokuji_sheat:
                                sokuji_txt += i + " "

                            sokuji_txt = str(sokuji_sheat).replace("[", "").replace("]", "").replace(",", "").replace("'", "")

                            print(sokuji_txt)

                        while txt_paste == False:

                            try:
                                pyperclip.copy(sokuji_txt)

                            except OSError:
                                txt_paste = False

                            else:
                                txt_paste = True
                                    
                                    

                        race_left = int(xw.Range(("O23")).value)

                    else:
                        print("入力に不備があります" + "\n" + "確認してください")
                        

                    race_count += 1


                    time.sleep(10)

                    #input()
                    
        
        #アイテムテーブルと即時画像
        elif frame_count == 3:

            frame_track = frame[956 : 1030, 471 : 1230]

            frame_track = cv2.cvtColor(frame_track, cv2.COLOR_BGR2GRAY)
            th, frame_track = cv2.threshold(frame_track, 100, 255, cv2.THRESH_OTSU)
            #cv2.imshow("Capture Live", frame_track)

            cv2.imwrite(r"capture\track_name.png", frame_track)

            img_org = Image.open(r"capture\track_name.png")
        
            result_track = tool.image_to_string(img_org, lang="eng", builder = builder).replace(" ", "").lower()
            

        
        
            if result_track in track_dict.keys() and not result_track == now_track:

                table_output(track_dict[result_track])

                now_track = result_track

                if sokuji_format != 0:

                    if xw.sheets.active.name != "入力":
                        ws.activate()

                    if race_count != 12:
                        #wb.activate()
                        #ws.activate()
                
                        xw.Range((22, race_count + 2)).value = track_dict[result_track]


            if xw.sheets.active.name == "入力" and sokuji_format != 0 and race_left != int(xw.Range(("O23")).value): #ここシート選択必須

                if xw.sheets.active.name != "入力":
                    ws.activate()
                
                if sokuji_format == 6:
                    img_rng = "AA50:AE51"

                else:
                    img_rng = "AH55:AR58"

                png_paste = False

                while png_paste == False:
                    
                    try:
                        sokuji_img = xw.Range(img_rng).to_png(r"output\sokuji.png")
                        
                    except OSError:
                        png_paste = False

                    else:
                        png_paste = True



                sokuji_txt = xw.Range(("J1")).value

                print(sokuji_txt)


                txt_paste = False

                if not len(sokuji_sheat) == 0:

                    sokuji_txt = ""
                            
                    for i in sokuji_sheat:
                        sokuji_txt += i + " "

                    sokuji_txt = str(sokuji_sheat).replace("[", "").replace("]", "").replace(",", "").replace("'", "")

                    print(sokuji_txt)

                while txt_paste == False:

                    try:
                        pyperclip.copy(sokuji_txt)

                    except OSError:
                        txt_paste = False

                    else:
                        txt_paste = True

                
                #ws.activate()

                #print(xw.Range(("J1")).value)

                race_left = int(xw.Range(("O23")).value)

                
            

            frame_count = 0

        else:
            frame_count += 1


    else:
        break

cap.release()
cv2.destroyAllWindows()
