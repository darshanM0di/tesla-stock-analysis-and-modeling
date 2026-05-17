"""Minimal example script to train a linear model using the project data layout.

Usage:
    python scripts/train_example.py
"""
import os
import pandas as pd
from src.models.train import train_linear_regression


def main():
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    csv_path = os.path.join(project_root, 'data', 'raw', 'TSLA_Stock.csv')
    if not os.path.exists(csv_path):
        print('TSLA_Stock.csv not found in data/raw')
        return

    df = pd.read_csv(csv_path, parse_dates=['Date'])
    if 'Close' not in df.columns:
        print('No Close column found in CSV')
        return

    X = df[['Open', 'High', 'Low', 'Volume']].fillna(0)
    y = df['Close']

    os.makedirs(os.path.join(project_root, 'models'), exist_ok=True)
    model = train_linear_regression(X, y, output_path=os.path.join(project_root, 'models', 'best_model.pkl'))
    print('Model trained and saved to models/best_model.pkl')


if __name__ == '__main__':
    main()
