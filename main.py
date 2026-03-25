from fastapi import FastAPI
import pandas as pd

app = FastAPI()

@app.get("/data")
def get_data():
    df = pd.read_csv("csv_fasapi\students_complete.csv")   # CSV load
    return df.to_dict(orient="records")