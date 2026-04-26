from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from database import BabyNameDatabase

app = FastAPI()
db = BabyNameDatabase()


@app.get("/")
def home():
    return {"message": "Baby Name API is running"}


@app.get("/nameinfo")
def name_info(name: str = Query(None)):
    if not name:
        return JSONResponse(
            status_code=400,
            content={"error": "Missing name parameter"}
        )

    data = db.get_name_data(name)

    if not data:
        return JSONResponse(
            status_code=404,
            content={"error": "Name not found"}
        )

    return data