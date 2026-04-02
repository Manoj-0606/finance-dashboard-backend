from fastapi import FastAPI
from app.database import Base, engine
from app.routes import users, records, dashboard

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Dashboard Backend")

app.include_router(users.router)
app.include_router(records.router)
app.include_router(dashboard.router)

@app.get("/")
def root():
    return {"message": "Finance Dashboard Backend API running"}