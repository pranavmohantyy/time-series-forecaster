import pandas as pd
import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error

def time_series_cv(df, model_func, n_splits=5, window_size=30):
    fold_size = len(df) // n_splits
    results = []
    for i in range(n_splits):
        train_end = (i + 1) * fold_size
        if train_end > len(df):
            break
        train = df.iloc[:train_end]
        test = df.iloc[train_end:train_end + window_size]
        if len(test) < window_size:
            break
        model = model_func(train)
        predictions = model.forecast(steps=window_size)
        rmse = np.sqrt(mean_squared_error(test['temperature'], predictions))
        mae = mean_absolute_error(test['temperature'], predictions)
        results.append({'rmse': rmse, 'mae': mae})
    return results
