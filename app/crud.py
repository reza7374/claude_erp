from sqlalchemy.orm import Session
from .models import Product, Inventory


def get_inventory(db: Session):

    results = (
        db.query(Product.name, Product.sku, Inventory.quantity)
        .join(Inventory, Product.id == Inventory.product_id)
        .all()
    )

    return results

def get_low_stock(db: Session):

    results = (
        db.query(Product.name, Product.sku, Inventory.quantity, Product.reorder_point)
        .join(Inventory)
        .filter(Inventory.quantity < Product.reorder_point)
        .all()
    )

    return results
