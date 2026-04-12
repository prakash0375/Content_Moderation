import random
from .dataset import get_task1_posts, get_task2_posts, get_task3_threads
from .models import Observation, Action, StepResult, ModerationAction
from .graders.grader1 import grade_task1
from .graders.grader2 import grade_task2
from .graders.grader3 import grade_task3


class ContentModerationEnv:
    def __init__(self, task_id: int = 1):
        self.task_id = task_id
        self.data = []
        self.current = None
        self.history = []
        self.index = 0
        self._load()

    def _load(self):
        if self.task_id == 1:
            self.data = get_task1_posts()
        elif self.task_id == 2:
            self.data = get_task2_posts()
        else:
            self.data = get_task3_threads()

    def reset(self):
        self.history = []
        self.index = 0

        self.current = random.choice(self.data)

        if self.task_id == 3:
            post = self.current["thread"][0]
        else:
            post = self.current["post"]

        return Observation(
            post=post,
            available_actions=[ModerationAction.APPROVE, ModerationAction.REMOVE, ModerationAction.FLAG_FOR_REVIEW, ModerationAction.REDUCE_DISTRIBUTION],
        )

    def step(self, action: Action) -> StepResult:

        if self.task_id == 1:
            reward = grade_task1(action, self.current["label"])
            done = True

        elif self.task_id == 2:
            reward = grade_task2(action, self.current["label"])
            done = True

        else:
            correct = self.current["labels"][self.index]
            reward = grade_task3(action, correct, {"previous": self.history})

            self.history.append(action.action_type.value)
            self.index += 1

            done = self.index >= len(self.current["thread"])

        return StepResult(
            reward=reward,
            done=done,
            info={"history": self.history},
        )

    def state(self):
        return {"task_id": self.task_id, "history": self.history}