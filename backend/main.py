from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine
from models import Base
from routes import router
from scheduler import start_scheduler

Base.metadata.create_all(bind=engine)
start_scheduler()

app = FastAPI(title="Enquiry Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
def root():
    return {"status": "Enquiry Assistant is running"}