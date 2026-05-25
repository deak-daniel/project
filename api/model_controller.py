from fastapi import APIRouter
from house_data_viewmodel import HouseViewModel
import numpy as np
import os
import pickle

router = APIRouter(
    prefix="/model",
    tags=["Model"],
    responses={404: {"description": "Not found"}}
)

@router.post("/predict")
def predict(house: HouseViewModel):
    try:
        import sys
        from pathlib import Path

        parent_dir = str(Path(__file__).parent.parent)
        if parent_dir not in sys.path:
            sys.path.insert(0, parent_dir)

        from neural_network import NeuralNetwork

        model_path = './../neural_network/model.pkl'
        x_scaler_path = './../neural_network/x_scaler.pkl'
        y_scaler_path = './../neural_network/y_scaler.pkl'

        if not os.path.exists(model_path) or not os.path.exists(x_scaler_path) or not os.path.exists(y_scaler_path):
            return { "error": "Model or scaler files not found. Please train the model first." }

        model = NeuralNetwork.load(model_path)
        with open(x_scaler_path, 'rb') as f:
            x_scaler = pickle.load(f)
        with open(y_scaler_path, 'rb') as f:
            y_scaler = pickle.load(f)

        input_data = np.array([
            house.area,
            house.bedrooms,
            house.bathrooms,
            house.stories,
            int(house.hasMainroad),
            int(house.hasGuestroom),
            int(house.hasBasement),
            int(house.hasHotwaterheating),
            int(house.hasAirconditioning),
            house.parking,
            int(house.prefarea),
            house.furnishingStatus
        ], dtype=float).reshape(1, -1)
        scaled_input = x_scaler.transform(input_data)
        scaled_prediction = model.predict(scaled_input[0])
        unscaled_prediction = y_scaler.inverse_transform([scaled_prediction])

        return { "input_data": house, "prediction": float(unscaled_prediction[0]) }

    except Exception as e:
        return { "error": str(e) }