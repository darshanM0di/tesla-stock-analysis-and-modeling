import pickle
from typing import Any


def load_model(path: str) -> Any:
    with open(path, 'rb') as f:
        return pickle.load(f)


def predict(model: Any, X):
    return model.predict(X)
