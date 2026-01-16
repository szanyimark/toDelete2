# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from routers import users, items

app = FastAPI()

app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(items.router, prefix="/items", tags=["Items"])