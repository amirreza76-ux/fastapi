from random import randrange
from typing import List

from fastapi import FastAPI, HTTPException,status,Response,Depends

import psycopg
from psycopg.rows import dict_row
import time


from . import models,schema,utils
from sqlalchemy.orm import Session
from .database import engine,SessionLocal, get_db
from .routers import user,post,auth,vote
from fastapi.middleware.cors import CORSMiddleware 

# models.Base.metadata.create_all(bind=engine)
app=FastAPI()

origins=[
    'http://127.0.0.1:8000',
    'https://127.0.0.1:8000'
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_headers=['*'],
    allow_methods=['*']
    )
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)




# while True:
#     try :
#         conn=psycopg.connect(host='localhost',dbname='fastapi',user='postgres',
#                              password='@Db1376126',row_factory=dict_row,)
#         cursor=conn.cursor() 
#         print('db connect')
#         break
#     except Exception as error:
#         print('connection down')
#         print(error)
#         time.sleep(2)


    







