from typing import Union
import model_controller
from fastapi import FastAPI

app = FastAPI()
app.include_router(model_controller.router)
