from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class StepCRequest(BaseModel):
    message: str
    uppercase: str
    reversed: str

@app.post("/stepC")
def stepC(req: StepCRequest):
    message = req.message
    uppercase = req.uppercase
    reversed_msg = req.reversed

    # Transformation : longueur
    length = len(message)

    return {
        "uppercase": uppercase,
        "reversed": reversed_msg,
        "length": length
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=9003, reload=True)
