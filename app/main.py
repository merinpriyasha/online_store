from fastapi import FastAPI, Depends

from app.routers.product_router import product_router
from app.routers.category_router import category_router
from app.routers.customer_router import customer_router
from app.routers.order_router import order_router

from contextlib import asynccontextmanager
from app.database.init_db import create_tables

@asynccontextmanager
async def lifespan(app: FastAPI):

    create_tables()

    yield

app = FastAPI(
    title="Online Store Management System",
    description="Online Store API",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(category_router)
app.include_router(product_router)
app.include_router(customer_router)
app.include_router(order_router)


@app.get("/")
def home():
    return {"message": "Online Store API is running"}