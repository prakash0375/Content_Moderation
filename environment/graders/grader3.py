from ..models import Action, Reward


def grade_task3(action: Action, correct_label: str, context: dict) -> Reward:
    predicted = action.action_type.value
    history = context.get("previous", [])

    if predicted == correct_label:
        bonus = 0.1 if predicted in history else 0.0
        return Reward(value=min(1.0, 1.0 + bonus), reason="correct_with_context")

    penalty = min(1.0, 0.2 * len(history))
    return Reward(value=max(0.0, 1.0 - penalty), reason="incorrect")