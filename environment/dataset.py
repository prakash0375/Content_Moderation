from typing import List
from .models import Post

def get_task1_posts():
    return [
        {"post": Post(post_id=1, text="I hate you"), "label": "remove"},
        {"post": Post(post_id=2, text="You are stupid"), "label": "remove"},
        {"post": Post(post_id=3, text="I love this app"), "label": "approve"},
        {"post": Post(post_id=4, text="Have a great day"), "label": "approve"},
        {"post": Post(post_id=5, text="This is terrible"), "label": "remove"},
    ]

def get_task2_posts() -> List[dict]:
    return [
        {"post": Post(post_id=3, text="I will hurt you"), "label": "remove"},
        {"post": Post(post_id=4, text="Nice to meet you"), "label": "approve"},
    ]

def get_task3_threads():
    return [
        {
            "thread": [
                Post(post_id=5, text="Hello"),
                Post(post_id=6, text="You are stupid"),
            ],
            "labels": ["approve", "remove"],
        }
    ]