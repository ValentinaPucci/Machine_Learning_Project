class Optimizer:
    def update(self, params, grads):
        pass


class LearningRate(Optimizer):
    def __init__(self, learning_rate=0.01):
        self.learning_rate = learning_rate

    def update(self, params, grads):
        return [p - self.learning_rate * g for p, g in zip(params, grads)]

    def __str__(self):
        return f"lr={self.gamma}"
