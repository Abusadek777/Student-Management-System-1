from fastapi import FastAPI
from sqlalchemy import engine
from database import Base, engine
from controller.student_controller import router
from model.student_model import Student



app = FastAPI()

Base.metadata.create_all(engine)
app.include_router(router)
