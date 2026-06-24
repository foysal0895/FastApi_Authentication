from sqlalchemy import Integer,Column,String,DateTime
from sqlalchemy.orm import declarative_base
import datetime

DBModel=declarative_base()

class User(DBModel):
    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)
    first_name=Column(String(100),nullable=False)
    last_name=Column(String(100),nullable=False)
    email=Column(String(100),nullable=False)
    phone=Column(String(20),nullable=False)
    password=Column(String(250),nullable=False)
    created_at=Column(DateTime,nullable=False,default=datetime.datetime.now)
    updated_at=Column(DateTime,nullable=False,default=datetime.datetime.now,onupdate=datetime.datetime.now)
