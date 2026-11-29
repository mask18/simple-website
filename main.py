from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

import uvicorn 


app = FastAPI()

app.mount("/simple-website/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home_website():
    return FileResponse("/simple-website/html/index.html", status_code=200)

@app.get("/images/smiling-doctor/")
def smiling_doctor():
    return FileResponse("images/улыбающийся врач.jpg", status_code=200)

@app.get("/images/pills/")
def pills():
    return FileResponse("images/таблетки.jpg", status_code=200)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8001, reload=True,)

