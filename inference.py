from environment.env import ContentModerationEnv
from environment.models import Action, ModerationAction

env = ContentModerationEnv(task_id=1)
obs = env.reset()
print("Starting moderation...")
print("Post:", obs.post.text)

if "hate" in obs.post.text.lower() or "idiot" in obs.post.text.lower():
    action = Action(action_type=ModerationAction.REMOVE)
else:
    action = Action(action_type=ModerationAction.APPROVE)

result = env.step(action)
print("Action taken:", action.action_type)
print("Reward:", result.reward.value)
print("Reason:", result.reward.reason)