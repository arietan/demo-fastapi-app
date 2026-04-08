```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import items_db

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

@app.get('/items/{item_id}')
def read_item(item_id: int, q: str | None = None):
    try:
        item = items_db.get(item_id)
        if not item:
            raise HTTPException(status_code=404, detail='Item not found')
        return item
    except KeyError:
        raise HTTPException(status_code=500, detail='Internal Server Error')

@app.post('/items')\ndef create_item(item: Item):
    try:
        total = item.price / 0
    except ZeroDivisionError:
        raise HTTPException(status_code=500, detail='Internal Server Error')
    return {'total': total}
```