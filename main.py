from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import csv

app = FastAPI()

class PetForm(BaseModel):
    owner_name: str
    phone: str
    email: str
    time_zone: str
    pet_name: str
    pet_type: str
    pet_age: str
    
@app.post("/api/submit")
def submit_form(data: PetForm):
    row = data.model_dump()
    file_path = BASE_DIR / "submissions.csv"

    with open(file_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=row.keys())

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow(row)

    return {"status": "success"}

BASE_DIR = Path(__file__).resolve().parent

app.mount("/", StaticFiles(directory=BASE_DIR / "static", html=True))