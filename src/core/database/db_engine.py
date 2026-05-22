from sqlmodel import create_engine, Session, SQLModel
from ...config import DATABASE_URL
from contextlib import contextmanager

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
    
@contextmanager
def get_session():
    session = Session(engine)
    try:
        yield session
        session.commit()
    except:
        session.rollback()
        raise
    finally:
        session.close()
        
#def get_session():
#    with Session(engine) as session:
#        yield session