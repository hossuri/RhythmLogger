import { Hono } from 'hono'
import { renderer } from './renderer'
import { Pool } from "pg"
import * as hinagata from "./hinagata"

const app = new Hono()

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
