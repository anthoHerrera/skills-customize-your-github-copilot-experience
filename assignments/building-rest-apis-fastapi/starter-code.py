from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel


app = FastAPI(title="Building REST APIs with FastAPI")


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float


items: dict[int, Item] = {
    1: Item(name="Notebook", description="A lined notebook", price=3.50),
}


@app.get("/items")
def get_items():
    return items


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found",
        )
    return items[item_id]
