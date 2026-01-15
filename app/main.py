from fastapi import FastAPI,Response,status,HTTPException
from typing import Optional
from pydantic import BaseModel
from random import randrange
import psycopg2
from psycopg2 import extras
import sqlalchemy  
from . import models,schemas,utils
from .database import engine,get_db
from sqlalchemy.orm import Session
from fastapi import Depends
from typing import List
from .routers import post,users,auth

# Create tables in the database
models.Base.metadata.create_all(bind=engine)


app=FastAPI()





#---------------this is without using ORM---------------------------------#
from psycopg2.extras import RealDictCursor                                #
try:                                                                      #
    conn = psycopg2.connect(                                              #              
        host="localhost",                                                 #
        dbname="fastapi",                                                 #       
        user="postgres",                                                  #
        password="Passwordalooho",                                        #
        cursor_factory=RealDictCursor     # <-- THIS IS THE FIX           #
    )                                                                     #
    cursor = conn.cursor()                                                #
    print("database connected successfully")                              #
except Exception as e:                                                    #
    print("Error connecting database:", e)                                #
#-------------------------------------------------------------------------#


app.include_router(post.router)
app.include_router(users.router)
app.include_router(auth.router)

# start from section 9 Relationships 8:06