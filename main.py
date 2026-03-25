from fastapi import FastAPI, HTTPException
import pandas as pd
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "students_complete.csv")

data = None

@app.on_event("startup")
def load_csv():
    global data
    try:
        print("Loading CSV from:", CSV_FILE)

        df = pd.read_csv(CSV_FILE)

        
        df = df.fillna("")   

        df.columns = df.columns.str.strip()

        data = df

        print("✅ CSV Loaded Successfully")

    except Exception as e:
        print("🔥 ERROR:", str(e))


@app.get("/")
def home():
    return {"message": "API Running 🚀"}


@app.get("/students")
def get_students():
    if data is None:
        raise HTTPException(status_code=500, detail="CSV not loaded")

    try:
        return data.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/students/{index}")
def get_student(index: int):
    if data is None:
        raise HTTPException(status_code=500, detail="CSV not loaded")

    try:
        return data.iloc[index].to_dict()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/check")
def check():
    return {
        "data_loaded": data is not None,
        "rows": len(data) if data is not None else 0
    }