import { Hono } from 'hono'
import { renderer } from './renderer'
import { db } from "./db";
import * as hinagata from "./hinagata"
import * as toOCR from "./sendToOCR"
import * as toDB from "./registerResults"

const app = new Hono()

app.use(renderer)

app.get('/', (c) => {
  return c.render(<h1>Hello!</h1>);
});

app.post("/api/results/ocr", async (c) =>{
  // pythonに送信

  const body = await c.req.parseBody({all: true});
  const images = body["images"] as File[];
  
  const results = await toOCR.postOCR(images);

  return c.json(results)
});

app.post("/api/results/register", async (c) =>{
  const body = await c.req.parseBody({all: true});
  const results = JSON.parse(body["results"] as string) as hinagata.ResultOCRResponse[];

  const userId = 0;

  await toDB.insertResultsBulk({userId, results})
});

/*app.get("/get_results", (c) =>{
  const queries = c.req.query();
})*/


export default app
