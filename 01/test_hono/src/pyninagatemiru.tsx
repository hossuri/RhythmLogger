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

const urlOCR = "http://localhost:8000/api/postOCR";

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
    const image: Buffer = await readFile(path);

    const base64: string = image.toString("base64");

    imgsS.push(base64)

}

async function sendToPython(request: hinagata.ResultOCRRequest){

  const response =
    await fetch(
      urlOCR,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(request)
      }
    );

    const data = await response.json() as hinagata.ResultOCRResponse[];
  
  return data;
}

/*async function insertResult(result: hinagata.ResultOCRResponse, gameId: Number, userId: Number){
  const queryResult = await db.query(
    `
    INSERT INTO results (
      user_id,
      chart_id,
      play_mode,
      judgement_json,
      raw_score,
      rate,
      lamp,
      played_at 
    )
      SELECT
          $1,
          c.chart_id,
          $2,
          $3,
          $4,
          $5,
          $6,
          $7,
          $8
        FROM charts c
        INNER JOIN songs s
            ON c.song_id = s.song_id
        INNER JOIN games g
            ON s.game_id = g.game_id
        WHERE
            g.game_id = $9
        AND s.song_title = $10
        AND c.difficulty = $11
        `,
        [
            userId,
            JSON.stringify(result.judgementJson),
            result.Score,
            result.rate,
            result.lamp,

            gameId,
            result.songTitle,
            result.difficulty
        ]
    );

    return queryResult;
}*/

  // pythonに送信


  /*const gameId = Number(body["gameId"]);
  const userId = Number(body["userId"]);*/
  let gameId = 0;
  let userId = 0;
  const images = imgsS;

  /*const imageFiles = (Array.isArray(images)
    ?images
    :[images]).filter(
      (item): item is File =>
        item instanceof File
    );*/

  let results = await sendToPython({images});

  console.log(results)
  
  // 返ってきたOCR結果をデータベースに登録



/*app.get("/get_results", (c) =>{
  const queries = c.req.query();

  

})*/
