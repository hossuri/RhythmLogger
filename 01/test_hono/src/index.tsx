import { Hono } from 'hono'
import { renderer } from './renderer'
import { Pool } from "pg"

const app = new Hono()

export type ResultRegisterRequest = {//登録用ひな形
  gameTitle: string;
  userId: number;
  songTitle: number;
  difficulty: string;

  playMode?: string;
  judgementJson: Record<string, number>;
  rawScore: number;
  rate: number;
  rank?: string;
  lamp: string;
  playedAt: string;
}

export type ResultSearchRequest = {//検索用ひな形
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
  const body = await c.req.json();
  // pythonに送信
  // 返ってきたOCR結果をデータベースに登録

  return c.json({ received: body})
})

/*app.get("/get_results", (c) =>{
  const queries = c.req.query();

  

})*/


export default app
