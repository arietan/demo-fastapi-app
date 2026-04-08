from fastapi import FastAPI

app = FastAPI(title="Demo API", version="0.2.0")

# In-memory store
items_db = {
    1: {"name": "Widget", "price": 9.99},
    2: {"name": "Gadget", "price": 24.50},
}


@app.get("/")
def root():
    return {"message": "Hello from Demo API"}


@app.get("/items")
def list_items():
    return {"items": list(items_db.values())}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    # BUG: no KeyError handling — causes 500 when item not found
    item = items_db[item_id]
    return {"item": item}


@app.post("/items")
def create_item(name: str, price: float):
    # BUG: division by zero when price is 0 (no validation)
    discount_factor = 100 / price
    new_id = max(items_db.keys()) + 1
    items_db[new_id] = {"name": name, "price": price, "discount_factor": discount_factor}
    return {"id": new_id, "item": items_db[new_id]}


@app.get("/health")
def health():
    return {"status": "ok"}
