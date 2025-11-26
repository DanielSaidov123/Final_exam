from fastapi import FastAPI, HTTPException, Request, UploadFile, File
from pydantic import BaseModel,Field
import sqlite3
import os
from datetime import datetime
import uvicorn
import csv
import io


app = FastAPI(title="Todo List API (SQLite)", version="1.0.0")

@app.middleware("http")
def print_middleware(request: Request, call_next):
    print(f"Request: {request.method} {request.url.path}")
    response = call_next(request)
    return response


class Soldier(BaseModel):
    Personal_number:int=Field()
    first_name:str
    last_name:str
    year:str
    distance_kilometers:int
    status_inlay:str





