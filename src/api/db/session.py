
from sqlalchemy.orm import Session
import sqlmodel
from sqlmodel import SQLModel
from .config import DATABSE_URL
if DATABSE_URL == "":
    raise NotImplementedError("DATABASE_URL needs to be set")
engine=sqlmodel.create_engine(DATABSE_URL)
def init_db():
    
    SQLModel.metadata.create_all(engine)
    
    
def get_session():
    with Session(engine) as session:
        yield session