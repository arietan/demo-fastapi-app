from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class Health(BaseModel):
    status: str

@app.get('/health')
def health_check():
    return {'status': 'healthy'}

if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8000)