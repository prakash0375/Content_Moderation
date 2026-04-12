from fastapi import FastAPI, Request
import random

app = FastAPI()

current_text = ""
history = []

@app.get("/")
def home():
    return {"status": "running"}

@app.post("/reset")
async def reset(req: Request):
    global current_text, history

    data = await req.json()
    current_text = data.get("text", "Hello")
    history = []

    return {
        "post_id": random.randint(1, 1000),
        "text": current_text,
        "actions": ["approve", "remove", "flag"]
    }

@app.post("/step")
async def step(req: Request):
    global history

    data = await req.json()
    action = data.get("action", "")
    confidence = data.get("confidence", 0.5)

    valid_actions = ["approve", "remove", "flag"]

    if action not in valid_actions:
        return {
            "reward": -1.0,
            "reason": "invalid action",
            "done": True,
            "info": {"history": history}
        }

    history.append(action)

    return {
        "reward": 1.0,
        "reason": "ok",
        "done": True,
        "info": {"history": history}
    }