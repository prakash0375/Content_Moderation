from fastapi import FastAPI
from pydantic import BaseModel
from environment.env import ContentModerationEnv
from environment.models import Action, ModerationAction

app = FastAPI()
env = ContentModerationEnv(task_id=1)

class ActionRequest(BaseModel):
    action: str
    confidence: float | None = None

@app.get("/")
def home():
    return {"message": "Content Moderation Env Running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/reset")
def reset():
    obs = env.reset()
    return {
        "post_id": obs.post.post_id,
        "text": obs.post.text,
        "actions": [a.value for a in obs.available_actions],
    }

@app.post("/step")
def step(req: ActionRequest):
    action = Action(
        action_type=ModerationAction(req.action),
        confidence=req.confidence,
    )

    result = env.step(action)

    return {
        "reward": result.reward.value,
        "reason": result.reward.reason,
        "done": result.done,
        "info": result.info,
    }