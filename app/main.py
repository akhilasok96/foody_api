from fastapi import FastAPI, Response, status, HTTPException
from app.items import items
from pydantic import BaseModel, Field
from uuid import UUID, uuid4
from datetime import datetime, timezone

def getItem(id):
    for item in items:
        if item['id'] == id:
            return item

def getItemIndex(id):
    for  index, item in enumerate(items):
        if item['id'] == id:
            return index

app = FastAPI()

class Item(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    price: float | None = 0.00
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    description: str  | None = None
    image_url: str | None = None
    is_available: bool = False
    
class UpdateItem(BaseModel):
    name: str
    price: float
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    description: str 
    image_url: str
    is_available: bool

@app.get("/")
def root():
    return {
        "message": "Foody API",
    }

@app.get("/items")
def get_items():
    return {"data": items} 

@app.get("/items/{id}")
def get_item(id: int):
    item = getItem(id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"item with id: {id} was not found!")
    return item

@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item(item: Item):
    items.append(item.model_dump())
    return item

@app.delete("/items/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(id: int):
    index = getItemIndex(id)
    if index == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"item with id: {id} was not found!")
    items.pop(index)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.put("/items/{id}")
def update_item(id: int, item: UpdateItem):
    index = getItemIndex(id)
    if index == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"item with id: {id} was not found!")
    item_dict = item.model_dump()
    item_dict['id'] = id
    items[index] = item_dict
    return {"data": item_dict}