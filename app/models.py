from pydantic import BaseModel

class Item(BaseModel):
    category_id: int = 9
    name: str
    portion_size: str = "Regular"
    price: float | None = 0.00
    description: str  | None = None
    is_vegetarian: bool = False
    spice_level: str = "Mild"
    image_url: str | None = None
    is_available: bool = False
    
class UpdateItem(BaseModel):
    name: str 
    price: float 
    is_available: bool
    
class PartialUpdateItem(BaseModel):
    name: str | None = None
    price: float | None = None
    is_available: bool | None = None
    