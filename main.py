from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Home",
    }

@app.get("/all_items")
def read_all_items():
    return {
        "id": 105,
        "created_at": "2026-05-27T13:17:17.905222+00:00",
        "name": "Four Cheese",
        "price": 15.37,
        "description": "A rich blend of mozzarella, gorgonzaola, parmesan, and creamy goat cheese.",
        "image_url": "https://images.unsplash.com/photo-1513104890138-7c749659a591?q=80&w=600&auto=format&fit=crop",
        "is_available": False
    }

