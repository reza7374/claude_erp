from sqlalchemy.orm import Session
from ..crud import get_low_stock, get_inventory


def get_low_stock_items(db: Session):

    items = get_low_stock(db)

    result = []

    for item in items:
        result.append({
            "product": item.name,
            "sku": item.sku,
            "quantity": item.quantity,
            "reorder_point": item.reorder_point
        })

    return result

def get_inventory_items(db):

    items = get_inventory(db)

    result = []

    for item in items:
        result.append({
            "product": item.name,
            "sku": item.sku,
            "quantity": item.quantity
        })

    return result

from sqlalchemy.orm import Session
from ..models import Product, Inventory


def get_product_inventory(db: Session, sku: str):

    item = (
        db.query(Product.name, Product.sku, Inventory.quantity)
        .join(Inventory, Product.id == Inventory.product_id)
        .filter(Product.sku == sku)
        .first()
    )

    if not item:
        return {"error": "product not found"}

    return {
        "product": item.name,
        "sku": item.sku,
        "quantity": item.quantity
    }
