from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import SessionLocal
from . import crud

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/inventory")
def inventory(db: Session = Depends(get_db)):
    return crud.get_inventory(db)


@app.get("/low-stock")
def low_stock(db: Session = Depends(get_db)):
    return crud.get_low_stock(db)
