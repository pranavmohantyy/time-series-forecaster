import pandas as pd

def add_lag_features(df, lags):
    for lag in lags:
        df[f'lag_{lag}'] = df['temperature'].shift(lag)
    return df

def add_rolling_stats(df, window):
    df['rolling_mean'] = df['temperature'].rolling(window=window).mean()
    df['rolling_std'] = df['temperature'].rolling(window=window).std()
    return df

def add_fourier_terms(df, period, num_terms):
    for i in range(1, num_terms + 1):
        df[f'fourier_sin_{i}'] = np.sin(2 * np.pi * i * df.index / period)
        df[f'fourier_cos_{i}'] = np.cos(2 * np.pi * i * df.index / period)
    return df