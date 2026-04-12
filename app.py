from fastapi import FastAPI
from pydantic import BaseModel
from environment.env import ContentModerationEnv
from environment.models import Action, ModerationAction
from model import predict_label

app = FastAPI()
env = ContentModerationEnv(task_id=1)

class ActionRequest(BaseModel):
    action: str
    confidence: float | None = None

class TextRequest(BaseModel):
    text:str

@app.get("/")
def home():
    return {"message": "Content Moderation Env Running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/reset")
def reset(req: TextRequest = None):
    from environment.models import Post

    if req and req.text:
        label = predict_label(req.text)

        env.current_item = {
            "post": Post(post_id=999, text=req.text),
            "label": label
        }

        return {
            "post_id": 999,
            "text": req.text,
            "actions": ["approve", "remove", "flag"]
        }

    else:
        obs = env.reset()
        return {
            "post_id": obs.post.post_id,
            "text": obs.post.text,
            "actions": [a.value for a in obs.available_actions],
        }

@app.post("/step")
def step(req: ActionRequest):

    if req.action not in ["approve", "remove", "flag_for_review", "reduce_distribution"]:
        return {
            "reward": 0.0,
            "reason": "invalid action",
            "done": True,
            "info": {}
        }

    try:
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

    except Exception:
        return {
            "reward": 0.0,
            "reason": "internal error",
            "done": True,
            "info": {}
        }