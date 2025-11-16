# src/data_processing.py
import pandas as pd

def load_history(path='../data/TCS_stock_history.csv'):
    return pd.read_csv(path)
