from fastapi import FastAPI
from app.routers import product_router, category_router

app = FastAPI(title="E-commerce API")

app.include_router(product_router.router)
app.include_router(category_router.router)