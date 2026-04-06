from fastapi import APIRouter,File,UploadFile


pdfRouter=APIRouter()



@pdfRouter.post("/pdfRouter")
async def PDFRouter(file:UploadFile=File(...)):
    try:
        if file:
            return "File Received"
    except Exception as e:
        return e

