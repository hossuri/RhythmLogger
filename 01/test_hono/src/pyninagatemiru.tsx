import { Hono } from 'hono'
import { renderer } from './renderer'
import { db } from "./db";
import * as hinagata from "./hinagata"
import open from "open";
import { Buffer } from "node:buffer";
import { readFile } from "node:fs/promises";
import path from "node:path";

const BASE_DIR: string = import.meta.dirname;

const app = new Hono()

const urlOCR = "http://localhost:8000/ocr";

const img1 = path.join(BASE_DIR, "img/IMG_7561.PNG")
const img2 = path.join(BASE_DIR, "img/IMG_7562.PNG")
const img3 = path.join(BASE_DIR, "img/IMG_8068.PNG")
const img4 = path.join(BASE_DIR, "img/IMG_8069.PNG")
const img5 = path.join(BASE_DIR, "img/IMG_8070.PNG")
const img6 = path.join(BASE_DIR, "img/IMG_8071.PNG")
const img7 = path.join(BASE_DIR, "img/IMG_8140.PNG")
const img8 = path.join(BASE_DIR, "img/IMG_8142.PNG")
const img9 = path.join(BASE_DIR, "img/IMG_8143.PNG")
const img10 = path.join(BASE_DIR, "img/IMG_8144.PNG")
const img11 = path.join(BASE_DIR, "img/IMG_8146.PNG")

const imgs: string[] = [img1, img2, img3, img4, img5, img6, img7, img8, img9, img10, img11]
const imgsS = []

for(const path of imgs){
    /*const image: Buffer = await readFile(path);

    const base64: string = image.toString("base64");*/

    const buffer = await readFile(path)
    const image : File = new File(
        [new Uint8Array(buffer)],
        path,
        {type: "image/png"}
    )

    imgsS.push(image)

}

async function sendToPython(request: hinagata.ResultOCRRequest){

    const formData = new FormData();

    for (const image of request["imageFiles"]){
        formData.append("images", image);
    }

    const response =
    
        await fetch(
        urlOCR,
        {
            method: "POST",
            body: formData
        }
        );

    const data = await response.json() as hinagata.ResultOCRResponse[];
  
  return data;
}


  // pythonに送信


  /*const gameId = Number(body["gameId"]);
  const userId = Number(body["userId"]);*/
  let gameId = 0;
  let userId = 0;
  const images = imgsS;

  const imageFiles = (Array.isArray(images)
    ?images
    :[images]).filter(
      (item): item is File =>
        item instanceof File
    );

  let results = await sendToPython({imageFiles});

  console.log(results)
  
  // 返ってきたOCR結果をデータベースに登録



/*app.get("/get_results", (c) =>{
  const queries = c.req.query();

  

})*/
