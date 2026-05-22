from sqlmodel import Session, select
from .models import Query, Product

def save_product(session: Session, product_data: dict, query_name: str):
    """
    Saves a product to the database associated with a specific query.
    """
    
    # Check if the query already exists.
    query = session.exec(
        select(Query).where(Query.name == query_name)
    ).first()
    
    # Create query if it doesn't exist
    if not query:
        query = Query(name=query_name)
        session.add(query)
        session.commit()
        session.refresh(query)
    
    # Check if product already exists to avoid duplicates.
    existing_product = session.exec(
        select(Product).where(
            Product.title == product_data["title"],
            Product.query_id == query.id
        )
    ).first()

    if existing_product:
        return existing_product
    
    # Create new product instance
    product = Product(
        title=product_data["title"],
        price=product_data["price"],
        seller=product_data["seller"],
        warranty=product_data["warranty"],
        image_url=product_data.get("image_url"),
        query_id=query.id
    )

    session.add(product)
    session.commit()
    session.refresh(product)
    return product

def get_product_by_name(session: Session, name: str):
    """
    Retrieves all products associated with a specific query name.
    """
    # Fetch the query entity first.
    query = session.exec(select(Query).where(Query.name == name)).first()
    
    # Return products if the query exists, otherwise empty list.
    return query.products if query else []
