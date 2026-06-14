from sqlalchemy.orm import Session
from ..crud import get_low_stock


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
