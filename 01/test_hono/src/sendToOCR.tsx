import * as hinagata from "./hinagata"

const urlOCR = "http://localhost:8000/api/ocr";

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
