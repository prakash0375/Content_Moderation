from environment.graders.grader1 import grade_task1
from environment.models import Action, ModerationAction

action = Action(action_type=ModerationAction.REMOVE)
result = grade_task1(action, "remove")
print(result)