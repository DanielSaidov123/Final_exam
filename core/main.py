from fastapi import FastAPI, HTTPException, Request, UploadFile, File
from pydantic import BaseModel,Field
import sqlite3
import os
from datetime import datetime
import uvicorn
import csv
import io


app = FastAPI(title="Todo List API (SQLite)", version="1.0.0")

 



@app.post("/assignWithCsv")
async def upload_csv(file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV file")
    
    contents = await file.read()
    x=import_csv_to_db(contents)
    print(x)
    return  import_csv_to_db(contents)



def import_csv_to_db(csv_content:bytes ) :
    try:
        csv_text = csv_content.decode('utf-8')
        csv_reader = csv.DictReader(io.StringIO(csv_text))
        print(csv_reader)
        arr_soldier=[]
        imported_count = 0

        for row in csv_reader:
            Personal_number = int(row.get('מספר אישי', '').strip())
            if not Personal_number:   
                continue
            first_name = str(row.get('שם פרטי', '').strip()) 
            last_name = str(row.get('שם משפחה', '').strip())  
            status_min=str(row.get('מין', '').strip()) 
            year=str(row.get('עיר מגורים', '').strip())
            distance_kilometers=int(row.get( 'מרחק מהבסיס', '').strip())
            
            arr_soldier.append(Soldier(Personal_number=Personal_number,first_name=first_name,last_name=last_name,status_min=status_min,year=year,distance_kilometers=distance_kilometers))

            imported_count += 1
        return arr_soldier
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error importing CSV: {str(e)}")
    
class Soldier(BaseModel):
    Personal_number:int
    first_name:str
    last_name:str
    status_min:str
    year:str
    distance_kilometers:int


class Room:
    def __init__(self ):
        self.list_soldier:list[Soldier]=[]
        self.soldier_in_the_room=0

    def add_soldier_to_room(self,soldier:Soldier):
        self.list_soldier.append(soldier)
        self.add_soldier_to_room+=1

    def download_soldier_room(self,soldier:Soldier):
        if not isinstance(soldier,Soldier):
            raise TabError
        for sold in self.list_soldier:
            if sold.Personal_number==soldier.Personal_number:
                self.list_soldier.remove(soldier)



    









if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)