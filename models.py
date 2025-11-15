from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

engine = create_engine("postgresql://username:password@localhost/resume_db")
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    phone = Column(String)
    skills = Column(Text)
    education = Column(Text)
    experience = Column(Text)

Base.metadata.create_all(engine)
