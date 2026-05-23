import math
import random
import numpy as np
import matplotlib.pyplot as plt

from neural_network import NeuralNetwork

def generate_pricing_data(num_samples):
    """
    Legenerál 'num_samples' darab szintetikus adatot a dinamikus árazó betanításához.
    Visszatérési érték: [[[x1, x2, x3], y], ...] formátumú lista.
    """
    samples = []
    
    for _ in range(num_samples):
        cost = random.uniform(0.1, 0.5)
        demand = random.uniform(0.0, 1.0)
        stock = random.uniform(0.0, 1.0)
        ideal_price = cost * 1.20
        ideal_price += demand * 0.30
        ideal_price -= stock * 0.20
        if ideal_price < cost:
            ideal_price = cost + 0.01

        x = [cost, demand, stock]
        y = ideal_price 
        
        samples.append([x, y])
        
    return samples


def main():
    train_data = generate_pricing_data(1000)
    nn = NeuralNetwork([3, 20, 10, 5, 1])
    nn.train(train_data, learning_rate=0.1, epochs=1000)
    
    test_data = [i[0] for i in generate_pricing_data(100)]
    predicted = []
    for i in test_data:
        predicted.append(nn.predict(i))
    plt.scatter([i[0][0] for i in train_data], [i[-1] for i in train_data])
    plt.scatter([i[0] for i in test_data], predicted)
    plt.show()

if __name__ == "__main__":
    main()