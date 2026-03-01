from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str


class ProductCreate(BaseModel):
    name: str
    price: float


class OrderCreate(BaseModel):
    user_id: int
    product_id: int