from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker
from models import Base



#  Update your credentials 
DATABASE_URL = "postgresql://postgres:Mounika93@127.0.0.1:5433/leave_db"

engine = create_engine(DATABASE_URL) 

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False) 

# Create tables
Base.metadata.create_all(bind=engine) 
 
def get_db(): 
    db = SessionLocal() 

    try: 
        yield db 
        
    finally: 
        db.close() 
