import pandas as pd
import requests

def download_temperature_data(city):
    url = f"https://www.ncdc.noaa.gov/cdo-web/api/v2/data?datasetid=GHCND&locationid=ZIP:{city}&startdate=2020-01-01&enddate=2020-12-31&limit=1000"
    headers = {"token": "YOUR_NOAA_API_TOKEN"}
    response = requests.get(url, headers=headers)
    data = response.json()
    temps = [(entry['date'], entry['value']) for entry in data['results']]
    df = pd.DataFrame(temps, columns=["date", "temperature"])
    df["date"] = pd.to_datetime(df["date"])
    df.set_index("date", inplace=True)
    return df

if __name__ == '__main__':
    city = '90210'
    df = download_temperature_data(city)
    df = add_lag_features(df, [1, 7])
    df = add_rolling_stats(df, 30)
    df = add_fourier_terms(df, 365, 5)
    print(df.head())