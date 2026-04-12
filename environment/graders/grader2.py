from ..models import Action, Reward


def grade_task2(action: Action, correct_label: str) -> Reward:
    predicted = action.action_type.value
    confidence = action.confidence or 0.5

    if predicted == correct_label:
        return Reward(value=round(1.0 * confidence, 2), reason="correct")

    partial = {
        ("remove", "flag_for_review"),
        ("flag_for_review", "remove"),
        ("flag_for_review", "reduce_distribution"),
        ("reduce_distribution", "flag_for_review"),
    }

    if (predicted, correct_label) in partial:
        return Reward(value=round(0.5 * confidence, 2), reason="partial")

    return Reward(value=0.0, reason="incorrect")