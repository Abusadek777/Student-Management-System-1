

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_database_a5m9_user:udIcxbAP4DzuJ1xryglxZ27pugqNEENO@dpg-dcqe3d7lk1mc73avk6g0-a.oregon-postgres.render.com/student_database_a5m9"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
