from sqlalchemy import create_engine, Column, Integer, String, Index
from sqlalchemy.orm import sessionmaker, Session,declarative_base
from fastapi import FastAPI,Depends
app = FastAPI()


'''Note  = > install sqlalchemy in terminal   pip install sqlalchemy'''
DATABASES_URL = "sqlite:///./sutendt.db"

''' Database connnection '''
engine  = create_engine(
  DATABASES_URL,
  connect_args={"check_same_thread":False}
)


# Session for database operations
sessionlLocal = sessionmaker(bind = engine)


Base = declarative_base()

# Database Model
class Todo(Base):
  __tablename__ = "Todos"
  id = Column(Integer,primary_key=True,index = True)
  title =Column(String)
  
  __table_args__ = (
        Index("idx_name", "title"),
    )


# Create database tables
Base.metadata.create_all(bind = engine)

# Database dependency
def get_db():
  db =  sessionlLocal()
  try:
    yield db
  finally:
    db.close()
      
  

@app.get('/')
def home(db:Session=Depends(get_db)):
  return{
    "message":"Database connect  succesfully"
  }
