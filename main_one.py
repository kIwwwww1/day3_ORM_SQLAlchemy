from sqlalchemy import create_engine, String, Integer, Column
from sqlalchemy.orm import declarative_base

engine = create_engine('postgresql://postgres:12345@localhost:5432/postgres', echo=False)
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(15), nullable=False)
    email = Column(String, nullable=False)


Base.metadata.create_all(engine)