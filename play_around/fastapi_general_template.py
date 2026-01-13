import uuid
from typing import List, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API Template")


# Data models
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float


# Fake database
db = {}


# CRUD Endpoints
@app.get("/")
def home():
    return {"status": "running", "docs": "/docs"}


@app.get("/items", response_model=List[Item])
def get_items():
    return list(db.values())


@app.get("/items/{item_id}")
def get_item(item_id: str):
    if item_id not in db:
        raise HTTPException(404, "Item not found")
    return db[item_id]


@app.post("/items")
def create_item(item: Item):
    item_id = str(uuid.uuid4())[:8]
    db[item_id] = {**item.dict(), "id": item_id}
    return db[item_id]


@app.put("/items/{item_id}")
def update_item(item_id: str, item: Item):
    if item_id not in db:
        raise HTTPException(404, "Item not found")
    db[item_id] = {**item.dict(), "id": item_id}
    return db[item_id]


@app.delete("/items/{item_id}")
def delete_item(item_id: str):
    if item_id not in db:
        raise HTTPException(404, "Item not found")
    return db.pop(item_id)
