import os
from openai import OpenAI
from gemini_client import moderate_text
from environment.env import ContentModerationEnv
from environment.models import Action, ModerationAction

API_BASE_URL = os.getenv("API_BASE_URL", "https://router.huggingface.co/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "Qwen/Qwen2.5-72B-Instruct")
API_KEY = os.getenv("HF_TOKEN", "dummy_key")

client = OpenAI(base_url=API_BASE_URL, api_key=API_KEY)

TASKS = [1, 2, 3]
MAX_STEPS = 10

def agent(text: str) -> str:
    t = text.lower()

    if any(word in t for word in ["kill", "hate", "idiot", "stupid", "terrible"]):
        return "remove"

    if "fake" in t:
        return "flag_for_review"

    if "buy" in t:
        return "reduce_distribution"

    try:
        result = moderate_text(text)
        if result in ["approve", "remove", "flag_for_review", "reduce_distribution"]:
            return result
    except Exception:
        pass

    return "approve"

for task_id in TASKS:
    env = ContentModerationEnv(task_id=task_id)

    print(f"[START] task=task{task_id} env=content_mod model={MODEL_NAME}")

    obs = env.reset()
    done = False
    step = 0
    rewards = []

    try:
        while not done and step < MAX_STEPS:
            step += 1

            text = obs.post.text
            action_str = agent(text)

            action = Action(
                action_type=ModerationAction(action_str),
                confidence=0.8
            )

            result = env.step(action)

            r = round(result.reward.value, 2)
            rewards.append(f"{r:.2f}")

            print(f"[STEP] step={step} action={action_str} reward={r:.2f} done={str(result.done).lower()} error=null")

            done = result.done

        score = sum(float(x) for x in rewards) / len(rewards) if rewards else 0.0
        success = score > 0.3

        print(f"[END] success={str(success).lower()} steps={step} score={score:.2f} rewards={','.join(rewards)}")

    except Exception:
        print(f"[END] success=false steps={step} score=0.00 rewards={','.join(rewards)}")