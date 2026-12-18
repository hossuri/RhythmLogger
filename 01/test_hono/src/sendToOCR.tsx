import * as hinagata from "./hinagata"
//import { readFile } from "node:fs/promises";
//import path from "node:path";

const urlOCR = "http://localhost:8000/api/ocr";

/*const BASE_DIR: string = import.meta.dirname;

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
const imgsS = []*/

/*for(const path of imgs){

    const buffer = await readFile(path)
    const image : File = new File(
        [new Uint8Array(buffer)],
        path,
        {type: "image/png"}
    )

    imgsS.push(image)

}*/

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

    return await response.json() as hinagata.ResultOCRResponse[];
}

export async function postOCR(Files: File[]){

  const imageFiles = (Array.isArray(Files)
    ?Files
    :[Files]).filter(
      (item): item is File =>
        item instanceof File
    );

  return await sendToPython({imageFiles});
}

//console.log(await postOCR(imgsS))
