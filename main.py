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


def generate_sine_data(num_samples):
    """
    Szinuszhullámot generál.
    Bemenet (x): 1 darab szám 0.0 és 1.0 között (0-tól 360 fokig / 2Pi-ig).
    Kimenet (y): A szinusz értéke, 0.0 és 1.0 közé skálázva.
    """
    samples = []
    
    for _ in range(num_samples):
        x_val = random.uniform(0.0, 1.0)
        raw_sin = math.sin(2 * math.pi * x_val)
        y_val = (raw_sin + 1.0) / 2.0
        samples.append([[x_val], y_val])
        
    return samples

def main():
    # samples = [
    #     [[1.0, 2.0], 4.0],   # (2 * 1.0) + 2.0 = 4.0
    #     [[2.0, 1.0], 5.0],   # (2 * 2.0) + 1.0 = 5.0
    #     [[3.0, 1.5], 7.5],   # (2 * 3.0) + 1.5 = 7.5
    #     [[0.5, 0.5], 1.5],   # (2 * 0.5) + 0.5 = 1.5
    #     [[4.0, 0.0], 8.0],   # (2 * 4.0) + 0.0 = 8.0
    #     [[0.0, 3.0], 3.0],   # (2 * 0.0) + 3.0 = 3.0
    #     [[2.5, 2.5], 7.5],   # (2 * 2.5) + 2.5 = 7.5
    #     [[1.5, 1.0], 4.0]    # (2 * 1.5) + 1.0 = 4.0
    # ]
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