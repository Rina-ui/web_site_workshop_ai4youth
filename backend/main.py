
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from io import BytesIO

from backend.processing import process_dataset

app = FastAPI(
    title="Data Art API",
    description="Convert CSV files into artistic parameters",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Data Art API is running"}


@app.post("/api/process")
async def process_csv(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV file"
        )

    try:
        contents = await file.read()

        result = process_dataset(BytesIO(contents))

        return result

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Could not process CSV: {str(error)}"
        )
