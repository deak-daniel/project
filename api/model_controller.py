import sys
import os
from pathlib import Path as PathlibPath

sys.path.insert(0, str(PathlibPath(__file__).parent.parent))

from fastapi import APIRouter
from house_data_viewmodel import HouseViewModel
from neural_network import NeuralNetwork
import numpy as np
from typing import Optional, cast

router = APIRouter(
    prefix="/model",
    tags=["Model"],
    responses={404: {"description": "Not found"}}
)

nnModel: Optional[NeuralNetwork] = None

def load_model() -> NeuralNetwork:
    global nnModel
    if nnModel is None:
        model_path = './neural_network/model.pkl'
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found at {model_path}. Please train the model first by running: python neural_network/model_train.py")
        nnModel = NeuralNetwork.load(model_path)
    return cast(NeuralNetwork, nnModel)

@router.post("/predict")
def predict(house: HouseViewModel):
    model = load_model()
    input_data = np.array([house.area, house.bedrooms, house.bathrooms, house.stories, house.hasMainroad, house.hasGuestroom, house.hasBasement, house.hasHotwaterheating, house.hasAircondiontioning, house.parking, house.prefarea, house.furnishingStatus])
    prediction = model.predict(input_data)
    return { "modelPrediction": prediction }