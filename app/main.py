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

# from .tools.inventory_tools import get_low_stock_items, get_inventory_items, get_product_inventory


# @app.get("/tool/low-stock")
# def low_stock_tool(db: Session = Depends(get_db)):
#     return get_low_stock_items(db)

# @app.get("/tool/inventory")
# def inventory_tool(db: Session = Depends(get_db)):
#     return get_inventory_items(db)

# @app.get("/tool/product-inventory/{sku}")
# def product_inventory(sku: str, db: Session = Depends(get_db)):
#     return get_product_inventory(db, sku)

from .tools.router import run_tool

@app.get("/agent/run-tool/{tool_name}")
def agent_run_tool(tool_name: str, sku: str | None = None, db: Session = Depends(get_db)):

    params = {}

    if sku:
        params["sku"] = sku

    return run_tool(db, tool_name, **params)
