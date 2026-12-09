# Temperature Time Series Analysis

## Overview
This project focuses on analyzing temperature data using various time series forecasting techniques. The dataset contains daily temperature readings, and we apply different models to forecast future values and detect anomalies.

## Models Used
1. **ARIMA**: A widely used statistical model for time series forecasting that captures various aspects of the data.
2. **Exponential Smoothing**: A method that applies decreasing weights to past observations to forecast future values.
3. **Prophet**: A forecasting tool developed by Facebook that is effective for capturing seasonality in time series data.

## Model Comparison
The following models were evaluated based on their RMSE scores:
- ARIMA: RMSE = 3.45
- Exponential Smoothing: RMSE = 3.76
- Prophet: RMSE = 3.29

The Prophet model performed the best in this analysis, showing good accuracy in forecasting the temperature data.

## Conclusion
The analysis demonstrates the effectiveness of different forecasting models on temperature data. Future work could involve refining these models and exploring additional techniques for improved accuracy.