from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

import uvicorn 


app = FastAPI()

app.mount("/simple-website/static", StaticFiles(directory="static"), name="static")

#web pages
@app.get("/")
def home_website():
    return FileResponse("/simple-website/html/index.html", status_code=200)

@app.get("/about/biperiden/")
def article_biperiden():
    return FileResponse("/simple-website/html/article-about-biperiden.html")   

@app.get("/about/elicea/")
def article_elicea():
    return FileResponse("/simple-website/html/article-about-Elicea.html")

@app.get("/about/latuda/")
def article_latuda():
    return FileResponse("/simple-website/html/article-about-latuda.html")

@app.get("/about/quetiapine/")
def article_quetiapine():
    return FileResponse("/simple-website/html/article-about-quetiapine.html")

#images 
@app.get("/images/smiling-doctor/")
def smiling_doctor():
    return FileResponse("images/улыбающийся врач.jpg", status_code=200)

@app.get("/images/pills/")
def pills():
    return FileResponse("images/таблетки.jpg", status_code=200)

@app.get("/images/Elicea/")
def Elicea():
    return FileResponse("images/элицея.jpg", status_code=200)

@app.get("/images/latuda/")
def latuda():
    return FileResponse("images/латуда.jpg", status_code=200)

@app.get("/images/quetiapine/")
def quetiapine():
    return FileResponse("images/кветиапин.jpg", status_code=200)

@app.get("/images/biperiden/")
def biperiden():
    return FileResponse("images/бипериден.jpg", status_code=200)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8001, reload=True,)

