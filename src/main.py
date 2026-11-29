from typing import Union

from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def Home():
    
    return {"message":"server is Live"}


