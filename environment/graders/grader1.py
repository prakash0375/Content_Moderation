from ..models import Action, Reward

def grade_task1(action: Action, correct_label: str) -> Reward:
    
    if action.action_type.value == correct_label:
        return Reward(value=1.0, reason="correct decision")
    else:
        return Reward(value=-1.0, reason="wrong decision")