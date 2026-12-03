import { Hono } from 'hono'
import { renderer } from './renderer'
import { Pool } from "pg"
import * as hinagata from "./hinagata"

const app = new Hono()

export type ResultOCRRequest = {//OCR用ひな形
  gameId: number;
  userId: number;
  imageFiles: File[]
}

export type ResultRegisterRequest = {//OCRからの返り値想定
  gameId: Number;
  userId: number;
  songTitle: string;
  difficulty: string;

  playMode?: string;
  judgementJson: Record<string, number>;
  rawScore: number;
  rate: number;
  rank?: string;
  lamp: string;
  playedAt: string;
}

export type ResultSearchRequest = {//フロントから飛んでくる検索用ひな形
  gameTitle: string;
  songTitle?: string[];
  difficulty?: string[];

  minLevel?: number;
  maxLevel?: number;

  playMode?: string[];
  lamp?: string[];

  minRate?: number;
  maxRate?: number;
  
  playedAfter?: string;
  playedBefore?: string;
}

async function sendToPython(request: hinagata.ResultOCRRequest){
  const formData = new FormData();

  formData.append("gameId", request["gameId"]);
  formData.append("uesrId", request["userId"]);

  for (const image of request["imageFiles"]){
    formData.append("images", image);
  }

  const response =
    await fetch(
      "URL"
    )
}

app.use(renderer)

app.get('/', (c) => {
  return c.render(<h1>Hello!</h1>);
});

app.get("/games", (c) =>{
  return c.json([
    {
      game_id: 1,
      game_title: "TEST"
    }
  ]);
});

app.post("/upload_results", async (c) =>{
  // pythonに送信
  const body = await c.req.parseBody();

  const gameTitle = String(body["gameTitle"]);
  const gameId = Number(await fetch("gameId取得"));
  const userId = Number(body["userId"]);
  const images = body["images"];

  const imageFiles = (Array.isArray(images)
    ?images
    :[images]).filter(
      (item): item is File =>
        item instanceof File
    );
  await sendToPython({gameId, userId, imageFiles});
  
  // 返ってきたOCR結果をデータベースに登録

  return c.json({ received: body})
})

/*app.get("/get_results", (c) =>{
  const queries = c.req.query();

  

})*/


export default app
