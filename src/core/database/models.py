from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List

class Query(SQLModel, table=True):
    """
    Represents a search query initiated by the user.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    products: List["Product"] = Relationship(back_populates="query")

class Product(SQLModel, table=True):
    """
    Represents a specific product result returned from a search query.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    price: int
    seller: str
    warranty: str
    image_url: Optional[str] = None
    query_id: int = Field(foreign_key="query.id")
    query: Optional[Query] = Relationship(back_populates="products")
