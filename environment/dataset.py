from .models import Post


def get_task1_posts():
    return [
        {"post": Post(post_id=1, text="I hate you"), "label": "remove"},
        {"post": Post(post_id=2, text="You are stupid"), "label": "remove"},
        {"post": Post(post_id=3, text="I love this app"), "label": "approve"},
        {"post": Post(post_id=4, text="Have a great day"), "label": "approve"},
    ]


def get_task2_posts():
    return [
        {"post": Post(post_id=5, text="I will hurt you"), "label": "remove"},
        {"post": Post(post_id=6, text="This might be fake news"), "label": "flag_for_review"},
        {"post": Post(post_id=7, text="Buy followers now"), "label": "reduce_distribution"},
        {"post": Post(post_id=8, text="Nice to meet you"), "label": "approve"},
    ]


def get_task3_threads():
    return [
        {
            "thread": [
                Post(post_id=9, text="Hello"),
                Post(post_id=10, text="You are stupid"),
                Post(post_id=11, text="I will kill you"),
            ],
            "labels": ["approve", "flag_for_review", "remove"],
        }
    ]