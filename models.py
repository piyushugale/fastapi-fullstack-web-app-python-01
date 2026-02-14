from pydantic import BaseModel

# pydantic base model for product
class Product(BaseModel):
    name: str
    description: str
    price: float
    quantity: int
    