from typing import List
from .models import Post

def get_task1_posts() -> List[dict]:
    return [
        {"post": Post(post_id=1, text="I hate you idiot"), "label": "remove"},
        {"post": Post(post_id=2, text="Have a great day"), "label": "approve"},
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