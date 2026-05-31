import pandas as pd
import numpy as np


def merge_datasets(df_weather, df_energy):
    """Inner join weather and energy DataFrames on date and one-hot encode boroughs.

    Returns the encoded DataFrame ready for modelling.
    """
    df_weather_copy = df_weather.copy()
    df_energy_copy = df_energy.copy()

    # Ensure date columns are strings YYYY-MM-DD
    df_weather_copy['date'] = df_weather_copy['date'].astype(str)
    df_energy_copy['date'] = df_energy_copy['date'].astype(str)

    df_joined = df_weather_copy.merge(df_energy_copy, on='date', how='inner')
    df_encoded = pd.get_dummies(df_joined, columns=['Borough'])
    return df_joined, df_encoded
