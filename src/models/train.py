import os
import pickle
from typing import Any

from sklearn.linear_model import LinearRegression


def train_linear_regression(X, y, output_path: str = 'models/best_model.pkl') -> Any:
    """Train a simple LinearRegression model and save it.

    Args:
        X: feature matrix
        y: target vector
        output_path: where to save the trained model
    Returns:
        trained model
    """
    model = LinearRegression()
    model.fit(X, y)
    if not os.path.isabs(output_path):
        project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
        output_path = os.path.join(project_root, output_path)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'wb') as f:
        pickle.dump(model, f)
    return model
