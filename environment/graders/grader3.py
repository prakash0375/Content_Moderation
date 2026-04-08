from ..models import Action, Reward

def grade_task3(action: Action, correct_label: str, context: dict) -> Reward:

    previous_decisions = context.get("previous", [])
    is_correct = action.action_type.value == correct_label

    if not is_correct:
        penalty = max(0.0, 1.0*len(previous_decisions))
        return Reward(value=penalty, reason="wrong with context penalty")

    return Reward(value=0.0, reason="correct in context")