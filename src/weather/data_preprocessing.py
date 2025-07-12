import pandas as pd
import numpy as np


def clean_dataframe(
    df,
    date_column='MEASUREMENT_DATE',
    date_format='%Y%m%d%H',
    columns_to_clean=None,
    missing_value=-999,
    fill_value=0
):
    """
    Cleans specified columns by replacing 'missing_value' with np.nan and then filling with 'fill_value'.
    Also extracts common datetime features.

    Parameters:
        df (pd.DataFrame): Input DataFrame.
        date_column (str): Name of the date column.
        date_format (str): Format to parse the date column.
        columns_to_clean (list): List of column names to clean.
        missing_value (numeric): Value to replace with NaN.
        fill_value (numeric): Value to fill NaNs after replacement.
    Returns:
        pd.DataFrame: Cleaned DataFrame.
    """
    df = df.copy()
    df['datetime'] = pd.to_datetime(
        df[date_column].astype(str), format=date_format)
    df['year'] = df['datetime'].dt.year
    df['month'] = df['datetime'].dt.month
    df['day'] = df['datetime'].dt.day
    df['hour'] = df['datetime'].dt.hour

    if columns_to_clean is not None:
        for col in columns_to_clean:
            df[col] = df[col].replace(missing_value, np.nan).fillna(fill_value)
    return df


def label_covid_period(year):
    if year == 2018:
        return 'Pre-COVID (2018)'
    elif year == 2021:
        return 'During COVID (2021)'
    elif year == 2024:
        return 'Post-COVID (2024)'
    else:
        return 'Other'


def add_covid_period(df):
    df = df.copy()
    df['covid_period'] = df['year'].apply(label_covid_period)
    return df
