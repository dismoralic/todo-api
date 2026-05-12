from fastapi import FastAPI
from app.routers import auth, tasks
from app.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Todo API", version="1.0.0")

app.include_router(auth.router)
app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "Todo API is running"}