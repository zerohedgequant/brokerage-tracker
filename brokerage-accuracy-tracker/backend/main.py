from fastapi import FastAPI
from database import engine
from models import Base

app = FastAPI(title="Indian Brokerage Accuracy Tracker")

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"status": "Database and tables created successfully"}
