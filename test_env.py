from environment.env import ContentModerationEnv
from environment.models import Action, ModerationAction

env = ContentModerationEnv(task_id=1)
obs = env.reset()

print("Post:", obs.post)

action = Action(action_type=ModerationAction.APPROVE)
result = env.step(action)

print("Reward:", result.reward)
print("Done:", result.done)