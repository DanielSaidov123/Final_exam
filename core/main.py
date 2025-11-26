from utils import *
from fastapi import FastAPI, HTTPException, Request, UploadFile, File
from pydantic import BaseModel,Field
import sqlite3
import os
from datetime import datetime
import uvicorn
import csv
import io
from operator import itemgetter

DB_FILE = "soldier_db.sqlite"


app = FastAPI(title="Todo List API (SQLite)", version="1.0.0")

 

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

@app.post("/assignWithCsv")
async def upload_csv(file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV file")
    
    contents = await file.read()
    x=import_csv_to_db(contents)
    print(x)
    return  import_csv_to_db(contents)


@app.get("/space" )
def get_space():
    m1=Maneger()
    return m1.get_getlist_soldier()
     

def import_csv_to_db(csv_content:bytes ) :

        
    try:
        csv_text = csv_content.decode('utf-8')
        csv_reader = csv.DictReader(io.StringIO(csv_text))
        print(csv_reader)
        arr_soldier=[]

        for row in csv_reader:
            Personal_number = int(row.get('מספר אישי', '').strip())
            if not Personal_number:   
                continue
            first_name = str(row.get('שם פרטי', '').strip()) 
            last_name = str(row.get('שם משפחה', '').strip())  
            status_min=str(row.get('מין', '').strip()) 
            year=str(row.get('עיר מגורים', '').strip())
            distance_kilometers=int(row.get( 'מרחק מהבסיס', '').strip())
            d={'מספר אישי':Personal_number,
                'שם פרטי':first_name,
               'שם משפחה':last_name,
               'מין':status_min,
               'עיר מגורים':year,
               'מרחק מהבסיס':distance_kilometers}
            
            arr_soldier.append(d)
            newlist = sorted(arr_soldier, key=itemgetter('מרחק מהבסיס'),reverse=True) 
             
        return newlist
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error importing CSV: {str(e)}")
    


 
    

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)