import { Hono } from 'hono'
import { renderer } from './renderer'
import { db } from "./db";
import * as hinagata from "./hinagata"

const app = new Hono()

const urlOCR = "http://localhost:8000/api/postOCR";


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

async function insertResult(result: hinagata.ResultOCRResponse, gameId: Number, userId: Number){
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
            result.playMode,
            JSON.stringify(result.judgementJson),
            result.rawScore,
            result.rate,
            result.lamp,

            gameId,
            result.songTitle,
            result.difficulty
        ]
    );

    return queryResult;
}

app.use(renderer)

app.get('/', (c) => {
  return c.render(<h1>Hello!</h1>);
});

app.post("/upload_results", async (c) =>{
  // pythonに送信
  const body = await c.req.parseBody();

  /*const gameId = Number(body["gameId"]);
  const userId = Number(body["userId"]);*/
  let gameId = 0;
  let userId = 0;
  const images = body["images"] as string;

  /*const imageFiles = (Array.isArray(images)
    ?images
    :[images]).filter(
      (item): item is File =>
        item instanceof File
    );*/

  let results = await sendToPython({images});
  
  // 返ってきたOCR結果をデータベースに登録

  const success = [];
  const failed = [];

  for(const result of results){

    try{

      await insertResult(result, 0, 0);

      success.push(result);
    }catch (error) {
      failed.push({
        result,
        reason: error
      });
    }
  }



  return c.json({ received: body})
  });

/*app.get("/get_results", (c) =>{
  const queries = c.req.query();

  

})*/


export default app
