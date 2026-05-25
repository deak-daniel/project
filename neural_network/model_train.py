import math
import random
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.decomposition import PCA

from neural_network import NeuralNetwork

TRAIN_SPLIT = 0.8

def sanitize_data(dataset: pd.DataFrame) -> pd.DataFrame:
    output_dataset = []
    yes_no_dict = {'yes':1, 'no':0}
    furnished = { i:index for index, i in enumerate(dataset['furnishingstatus'].unique())}

    output_dataset = dataset
    output_dataset['mainroad'] = dataset['mainroad'].map(yes_no_dict)
    output_dataset['guestroom'] = dataset['guestroom'].map(yes_no_dict)
    output_dataset['basement'] = dataset['basement'].map(yes_no_dict)
    output_dataset['hotwaterheating'] = dataset['hotwaterheating'].map(yes_no_dict)
    output_dataset['airconditioning'] = dataset['airconditioning'].map(yes_no_dict)
    output_dataset['prefarea'] = dataset['prefarea'].map(yes_no_dict)
    output_dataset['furnishingstatus'] = dataset['furnishingstatus'].map(furnished)
    return output_dataset

def save_model(nn: NeuralNetwork, x_scaler, y_scaler, filepath='neural_network/model.pkl'):
    nn.save(filepath)
    print(f"Model saved to {filepath}")

    with open('neural_network/x_scaler.pkl', 'wb') as f:
        pickle.dump(x_scaler, f)
    print("X scaler saved to neural_network/x_scaler.pkl")

    with open('neural_network/y_scaler.pkl', 'wb') as f:
        pickle.dump(y_scaler, f)
    print("Y scaler saved to neural_network/y_scaler.pkl")

def load_model(filepath='model.pkl'):
    nn = NeuralNetwork.load(filepath)
    print(f"Model loaded from {filepath}")
    return nn

def main():
    train_data = pd.read_csv("./Housing.csv")
    train_data = sanitize_data(train_data)
    x_train, x_test, y_train, y_test = train_test_split(train_data[['area','bedrooms','bathrooms','stories','mainroad','guestroom','basement','hotwaterheating','airconditioning','parking','prefarea','furnishingstatus']], train_data['price'], train_size=TRAIN_SPLIT)
    x_scaler = MinMaxScaler()
    y_scaler = MinMaxScaler()
    x_train = x_scaler.fit_transform(x_train)
    x_test = x_scaler.transform(x_test)
    y_train_scaled = y_scaler.transform(y_train.values.reshape(-1, 1)).flatten()
    y_test_scaled = y_scaler.transform(y_test.values.reshape(-1, 1)).flatten()
    nn = NeuralNetwork([12, 24, 12, 1])
    data = list(zip(x_train, y_train_scaled))
    nn.train(data, learning_rate=0.08, epochs=10000)

    predicted = []
    for i in x_test:
        predicted.append(y_scaler.inverse_transform([nn.predict(i)]))
        
    pca = PCA(n_components=1)
    x_pca = pca.fit_transform(x_train)
    x_test_pca = pca.fit_transform(x_test)
    plt.scatter(x_pca, y_train)
    plt.scatter(x_test_pca, predicted)
    plt.show()

    save_model(nn, x_scaler, y_scaler)

if __name__ == "__main__":
    main()
    
    
    
    