from fastapi import FastAPI
from database import Base, engine
from routers import users, products, orders

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Shop API")

app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)


@app.get("/")
def home():
    return {"message": "Shop API running 🚀"}