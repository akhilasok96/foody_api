from fastapi import FastAPI, Response, status, HTTPException, Depends
from app.models import Item, UpdateItem, PartialUpdateItem
from app.database import get_db_connection

app = FastAPI()

insert_sql = """
INSERT INTO menu_items 
(category_id, name, portion_size, price, description, is_vegetarian, spice_level, image_url, is_available)
VALUES (%(category_id)s, %(name)s, %(portion_size)s, %(price)s, %(description)s, %(is_vegetarian)s,
%(spice_level)s, %(image_url)s, %(is_available)s) RETURNING *
"""

@app.get("/")
def root():
    return {
        "message": "Tomato API",
    }

@app.get("/items")
def get_items(conn = Depends(get_db_connection)):
    # When you write: def get_items(conn = Depends(get_db_connection)):
    # You are telling FastAPI: "Before you run get_items, go run get_db_connection.
    # Whatever that function yields, plug it directly into the conn variable."
    cur = conn.cursor()
    cur.execute("SELECT * FROM menu_items")
    fetched_items = cur.fetchall()
    cur.close()
    return {"data": fetched_items}

@app.get("/items/{id}")
def get_item(id: int, conn = Depends(get_db_connection)):
    cur = conn.cursor()
    cur.execute("SELECT * FROM menu_items WHERE id = %s", (id,))
    fetched_item = cur.fetchone()
    cur.close()
    if not fetched_item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"item with id: {id} was not found!")
    return fetched_item

@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item(item: Item, conn = Depends(get_db_connection)):
    cur = conn.cursor()
    new_item = item.model_dump()
    cur.execute(insert_sql, new_item)
    result = cur.fetchone()
    cur.close()
    conn.commit()
    return result

@app.delete("/items/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(id: int, conn = Depends(get_db_connection)):
    cur = conn.cursor()
    cur.execute("DELETE FROM menu_items WHERE id = %s RETURNING *", (id,))
    deleted_item = cur.fetchone()
    cur.close()
    conn.commit()
    if deleted_item == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"item with id: {id} was not found!")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.put("/items/{id}")
def update_item(id: int, item: UpdateItem, conn = Depends(get_db_connection)):
    cur = conn.cursor()
    cur.execute("UPDATE menu_items SET name = %s, price = %s, is_available = %s WHERE id = %s RETURNING *",
                (item.name, item.price, item.is_available, id))
    updated_item = cur.fetchone()
    cur.close()
    conn.commit()
    if updated_item == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"item with id: {id} was not found!")
    return {"data": updated_item}

@app.patch("/items/{id}")
def partial_update_item(id: int, item: PartialUpdateItem, conn = Depends(get_db_connection)):
    # Extract only the fields the user actually sent
    update_data = item.model_dump(exclude_unset=True)
    
    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="No fields provided to update."
        )
    
    data_keys = update_data.keys()
    set_clauses = [f"{key} = %({key})s" for key in data_keys]
    set_query = ", ".join(set_clauses)
    query = f"UPDATE menu_items SET {set_query} WHERE id = %(id)s RETURNING *"
    
    update_data["id"] = id
    cur = conn.cursor()
    cur.execute(query, update_data)
    updated_item = cur.fetchone()
    cur.close()
    conn.commit()
    
    if updated_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"item with id: {id} was not found!"
        )
        
    return {"data": updated_item}