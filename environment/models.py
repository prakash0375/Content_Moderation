from enum import Enum
from typing import List, Optional
from pydantic import BaseModel


class ModerationAction(str, Enum):
    APPROVE = "approve"
    REMOVE = "remove"
    FLAG_FOR_REVIEW = "flag_for_review"
    REDUCE_DISTRIBUTION = "reduce_distribution"


class Action(BaseModel):
    action_type: ModerationAction
    confidence: Optional[float] = 0.5


class Post(BaseModel):
    post_id: int
    text: str


class Observation(BaseModel):
    post: Post
    available_actions: List[ModerationAction]


class Reward(BaseModel):
    value: float
    reason: str


class StepResult(BaseModel):
    reward: Reward
    done: bool
    info: dict