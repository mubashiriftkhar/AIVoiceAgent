# uvicorn main:app --reload
from fastapi import FastAPI
from Routers.pdfRouter import pdfRouter
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],
)
app.include_router(pdfRouter)