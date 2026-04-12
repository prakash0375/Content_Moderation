from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()

class ResetRequest(BaseModel):
    text: str = "Hello"

class StepRequest(BaseModel):
    action: str
    confidence: float = 0.5

current_text = ""
history = []

@app.post("/reset")
def reset(req: ResetRequest):
    global current_text, history
    current_text = req.text
    history = []

    return {
        "post_id": random.randint(1, 1000),
        "text": current_text,
        "actions": ["approve", "remove", "flag"]
    }

@app.post("/step")
def step(req: StepRequest):
    global history

    valid = ["approve", "remove", "flag"]

    if req.action not in valid:
        return {
            "reward": -1.0,
            "reason": "invalid action",
            "done": True,
            "info": {"history": history}
        }

    history.append(req.action)

    return {
        "reward": 1.0,
        "reason": "ok",
        "done": True,
        "info": {"history": history}
    }