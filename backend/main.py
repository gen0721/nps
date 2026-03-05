from fastapi import FastAPI
from routes import router
from models import Base
from database import engine

app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(router)

@app.get("/")
def home():
    return {"status": "Marketplace API running"}
