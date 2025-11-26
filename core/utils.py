from fastapi import FastAPI, HTTPException, Request, UploadFile, File
from pydantic import BaseModel,Field
import sqlite3
import os
from datetime import datetime
import uvicorn
import csv
import io


class Soldier(BaseModel):
    Personal_number:int
    first_name:str
    last_name:str
    status_min:str
    city:str
    distance_kilometers:int


class Room:
    def __init__(self ):
        self.list_soldier:list[Soldier]=[]
        self.soldier_in_the_room=0

    def add_soldier_to_room(self,soldier:Soldier):
        if self.soldier_in_the_room<8:
            self.list_soldier.append(soldier)
            self.soldier_in_the_room+=1
            print( "נוסף בהצלחה")

    def download_soldier_room(self,soldier:Soldier):
        if not isinstance(soldier,Soldier):
            raise TabError
        for sold in self.list_soldier:
            if sold.Personal_number==soldier.Personal_number:
                self.list_soldier.remove(soldier)
                self.soldier_in_the_room-=1
    def print_all(self):
        for s in self.list_soldier:
            print(f"id: {s.Personal_number} name: {s.first_name} {s.last_name}")

 
        

class Residential_house:
    def __init__(self):
        self.list_of_rooms:list[Room]=[]
        self.add_room_to_Residential_house=0

    def add_roon_to_Residential_house(self,room:Room):
        if self.add_room_to_Residential_house<10:
            self.list_of_rooms.append(room)
            self.add_room_to_Residential_house+=1
        else:
            return f"אין מקום במגורים"


class Maneger:
    def __init__(self):
      self.list_of_rooms:list[Room]=[]
      self.list_soldier:list[Soldier]=[]
      self.list_residential_house:list[Residential_house]=[]

    def sssAssigning_soldiers_to_roomss(self,list_dic:list[dict]):
        number=0
        flag=0
        arr=[]
        len_arr=len(list_dic)
        for _ in range(2):
          for _ in range(10):
              flag+=1
              for sol in list_dic:
                  d1=Soldier(Personal_number=sol['מספר אישי'],first_name=sol['שם פרטי'],last_name=sol["שם משפחה"],status_min=sol['מין'],city=sol['עיר מגורים'],distance_kilometers=sol['מרחק מהבסיס'])
                  r1=Room() 
                  r1.add_soldier_to_room(d1)
                  self.list_of_rooms.append(d1)
                  arr.append(r1)
                  number+=1
                  if number%8==0 and number!=0:
                      break
              self.list_soldier.append(self.list_of_rooms)
              if flag==10:
                  
                  break
          self.list_residential_house.append(self.list_soldier)

    def get_getlist_soldier(self):
        return len(self.list_soldier)
