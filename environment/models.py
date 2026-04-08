# models.py
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel

# actions that moderator can take
class ModerationAction(str, Enum):
    APPROVE = "approve"
    REMOVE = "remove"
    FLAG = "flag"

# input action from agent
class Action(BaseModel):
    action_type: ModerationAction
    confidence: Optional[float] = None  # used in advanced tasks

# single post structure
class Post(BaseModel):
    post_id: int
    text: str

# observation given to agent
class Observation(BaseModel):
    post: Post
    available_actions: List[ModerationAction]

# reward returned after action
class Reward(BaseModel):
    value: float
    reason: str

# step result (what env returns)
class StepResult(BaseModel):
    reward: Reward
    done: bool
    info: dict