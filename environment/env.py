import random

from .dataset import get_task1_posts, get_task2_posts, get_task3_threads
from .models import Observation, Action, Reward, StepResult, ModerationAction
from .graders.grader1 import grade_task1
from .graders.grader2 import grade_task2
from .graders.grader3 import grade_task3


class ContentModerationEnv:
    def __init__(self, task_id: int = 1):
        self.task_id = task_id
        self.data = []
        self.current_index = 0
        self.current_item = None
        self.history = []

        self._load_data()

    def _load_data(self):
        if self.task_id == 1:
            self.data = get_task1_posts()
        elif self.task_id == 2:
            self.data = get_task2_posts()
        else:
            self.data = get_task3_threads()

    def reset(self):
        self.current_index = 0
        self.history = []

        if self.task_id in [1, 2]:
            self.current_item = random.choice(self.data)

            return Observation(
                post=self.current_item["post"],
                available_actions=[
                    ModerationAction.APPROVE,
                    ModerationAction.REMOVE,
                    ModerationAction.FLAG,
                ],
            )

        else:
            self.current_item = random.choice(self.data)
            first_post = self.current_item["thread"][0]

            return Observation(
                post=first_post,
                available_actions=[
                    ModerationAction.APPROVE,
                    ModerationAction.REMOVE,
                    ModerationAction.FLAG,
                ],
            )

    def step(self, action: Action) -> StepResult:
        if self.task_id == 1:
            correct = self.current_item["label"]
            reward = grade_task1(action, correct)

        elif self.task_id == 2:
            correct = self.current_item["label"]
            reward = grade_task2(action, correct)

        else:
            idx = len(self.history)
            correct = self.current_item["labels"][idx]

            reward = grade_task3(
                action,
                correct,
                context={"previous": self.history},
            )

        self.history.append(action.action_type.value)

        done = True if self.task_id in [1, 2] else len(self.history) >= len(self.current_item["thread"])

        return StepResult(
            reward=reward,
            done=done,
            info={"history": self.history},
        )

    def state(self):
        return {
            "task_id": self.task_id,
            "history": self.history,
        }