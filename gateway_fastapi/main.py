from fastapi import FastAPI
from pydantic import BaseModel
import httpx
import uvicorn

app = FastAPI()

class ChainRequest(BaseModel):
    message: str

@app.post("/api/chain")
def chain(req: ChainRequest):
    payload = {"message": req.message}

    with httpx.Client() as client:
        # Appeler Service A
        r = client.post("http://127.0.0.1:9001/stepA", json=payload)
        return r.json()

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
