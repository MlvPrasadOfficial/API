from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="02 FastAPI Basics")


class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True


@app.get("/")
def root():
    return {"message": "FastAPI is running!"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


# Path parameter + optional query parameter
@app.get("/items/{item_id}")
def get_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "query": q}


# POST with Pydantic request body
@app.post("/items")
def create_item(item: Item):
    return {"created": item}
