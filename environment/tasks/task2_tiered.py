from ..dataset import generate_binary_posts
import random

class Task2Tiered:
    def __init__(self):
        self.posts = []
        self.index = 0

    def _generate_data(self):
        data = []
        for i in range(10):
            r = random.random()

            if r < 0.25:
                label = "remove"
                content = "I will hurt you"
            elif r < 0.5:
                label = "flag_for_review"
                content = "This news might be fake"
            elif r < 0.75:
                label = "reduce_distribution"
                content = "Buy cheap followers now!!!"
            else:
                label = "approve"
                content = "Lovely weather today"

            data.append({
                "id": i,
                "content": content,
                "label": label
            })

        return data

    def reset(self):
        self.posts = self._generate_data()
        self.index = 0
        return self.posts[self.index]

    def step(self, action):
        current = self.posts[self.index]

        done = False
        if self.index == len(self.posts) - 1:
            done = True
        else:
            self.index += 1

        return current, done