import numpy as np

def create_dataset(data, window_size):
    X, y = [], []
    for i in range(len(data) - window_size):
        X.append(data[i:i + window_size])
        y.append(data[i + window_size])
    return np.array(X), np.array(y)

class SimpleLSTM:
    def __init__(self, window_size):
        self.window_size = window_size
        self.weights = np.random.rand(window_size)
        self.bias = np.random.rand()

    def predict(self, input_seq):
        return np.dot(input_seq, self.weights) + self.bias

    def train(self, data, epochs=100):
        for _ in range(epochs):
            X, y = create_dataset(data, self.window_size)
            for i in range(len(X)):
                prediction = self.predict(X[i])
                error = y[i] - prediction
                self.weights += error * X[i]
                self.bias += error

    def forecast(self, data):
        last_window = data[-self.window_size:]
        return self.predict(last_window)