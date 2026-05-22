from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ...core.database import save_product, get_product_by_name, get_session

router = APIRouter(prefix="/api/shopai/product", tags=["product"])

@router.post("/{query}")
def save_new_product(product_data: dict, query: str, session: Session = Depends(get_session)):
    new_product = save_product(session, product_data, query)
    return {
    "id": new_product.id,
    "title": new_product.title,
    "price": new_product.price,
    "seller": new_product.seller,
    "warranty": new_product.warranty,
    "query_id": new_product.query_id,
    }

@router.get("/{name}", response_model=list[dict])
def get_product(name: str, session: Session = Depends(get_session)):
    producs = get_product_by_name(session, name)
    if not producs:
        raise HTTPException(status_code=404, detail="not is product.")
    return producs
