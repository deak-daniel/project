import numpy as np

class NeuralNetwork:
    def __init__(self, layers: list):
        self.layers = layers
        self.weights = []
        self.activations = []
        for i in range(len(layers) - 1):
            fan_in = layers[i]
            fan_out = layers[i + 1]
            limit = np.sqrt(6 / (fan_in + fan_out))
            W = np.random.uniform(-limit, limit, (fan_out, fan_in))
            self.weights.append(W)
    
    def _init_weights(self, in_num, out_num, weights):
        limit = np.sqrt(6 / (in_num + out_num))
        weights = np.random.uniform(-limit, limit, (out_num, in_num))
        return weights
    
    def _activation(self, x):
        return 1 / (1 + np.exp(-x))
    
    def _activation_derivative(self, x):
        return x * (1.0 - x)
    
    def _feedforward(self, input):
        self.activations = [np.array(input)]
        for W in range(len(self.weights)-1):
            input = self._activation(np.dot(self.weights[W], input))
            self.activations.append(np.array([input]))
        return np.dot(self.weights[-1], input)
        
    
    def _backpropagate(self, prediction, expected, learning_rate=0.01):
        error = expected - prediction
        # calculate deltas
        delta = []
        for i in reversed(range(len(self.weights))):
            if i == len(self.weights)-1:
                delta.append(np.array(error))
            else:
                helper = np.dot(delta[-1], self.weights[i+1]) * self._activation_derivative(self.activations[i+1])
                delta.append(helper)
        delta.reverse()
        # update weights    
        for i in reversed(range(len(delta))):
            if i == len(self.weights)-1:
                self.weights[i] += learning_rate * delta[i].reshape((1, 1)) * self.activations[i].reshape((1, self.layers[i]))
            else:
                self.weights[i] += learning_rate * delta[i].reshape((self.layers[i+1], 1)) * self.activations[i].reshape((1, self.layers[i]))
            
    
    def train(self, samples, learning_rate=0.01, epochs=1000):
        for epoch in range(epochs):
            sum_error = 0.0
            for input, expected in samples:
                output = self._feedforward(input)
                error = expected - output
                sum_error += np.sum(error ** 2)
                self._backpropagate(output, expected, learning_rate)
            if epoch % 100 == 0:
                print(f"Epoch {epoch}, Error: {sum_error}")
                
    def predict(self, input):
        return self._feedforward(input)
    