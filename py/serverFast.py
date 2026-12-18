from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import saitohkosuke
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/ocr")
async def ocr(
    images: list[UploadFile] = File()
):

    imageList = [await img.read() for img in images]

    responseOCR = saitohkosuke.createResponse(imageList)

    return {"body": responseOCR}

if __name__ == "__main__":
    uvicorn.run("serverFast:app", host="127.0.0.1", port=8000, reload=True)