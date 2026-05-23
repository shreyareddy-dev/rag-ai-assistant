from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from rag_pipeline import process_pdf, ask_question

import shutil
import os
import traceback

app = FastAPI()

# CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

vectorstore = None


@app.get("/")
def home():

    return {
        "message": "RAG AI Assistant Running Successfully"
    }


@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):

    global vectorstore

    try:

        os.makedirs("data", exist_ok=True)

        file_path = f"data/{file.filename}"

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        vectorstore = process_pdf(file_path)

        return {
            "message": "PDF uploaded successfully"
        }

    except Exception as e:

        print(traceback.format_exc())

        return {
            "error": str(e)
        }


@app.get("/ask/")
def ask(query: str):

    global vectorstore

    try:

        if vectorstore is None:

            return {
                "error": "Please upload PDF first"
            }

        response = ask_question(
            vectorstore,
            query
        )

        return {
            "answer": response
        }

    except Exception as e:

        print(traceback.format_exc())

        return {
            "error": str(e)
        }