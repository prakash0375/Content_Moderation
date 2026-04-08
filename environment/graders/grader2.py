from ..models import Action, Reward

def grade_task2(action: Action, correct_label: str) -> Reward:
  
    is_correct = action.action_type.value == correct_label
    confidence = action.confidence if action.confidence is not None else 0.5

    if is_correct:
        reward = 1.0 * confidence
        return Reward(value=reward, reason="correct with confidence")
    else:
        return Reward(value=-1.0, reason="incorrect decision")