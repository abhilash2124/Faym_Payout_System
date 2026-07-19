from fastapi import FastAPI
from sqlalchemy.orm import Session

from app.database import Base, engine, SessionLocal
from app import models
from app.routers import router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)


@app.on_event("startup")
def seed_data():
    db: Session = SessionLocal()

    if db.query(models.User).count() == 0:
        user = models.User(name="Abhilash")
        db.add(user)

    if db.query(models.Brand).count() == 0:
        brand = models.Brand(name="Amazon")
        db.add(brand)

    db.commit()
    db.close()


@app.get("/")
def root():
    return {"message": "Faym Payout System"}