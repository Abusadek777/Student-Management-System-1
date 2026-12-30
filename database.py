

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_database_et52_user:K1SRiZZ1suBiKawWq5qUeiVaRS7Y1TJO@dpg-dcq9mg3rjlhs73fl0v2g-a.virginia-postgres.render.com/student_database_et52"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
