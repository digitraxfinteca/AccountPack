
from fastapi import FastAPI
from app.routers import sales
app = FastAPI(title="Dtrax SaaS")
app.include_router(sales.router)
